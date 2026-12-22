"""Plans the Daily Dive: 7 prompts a day for three years, saved to src/schedule.json. Run after build_questions.py.
Rules: a prompt stays away for at least GAP days. Two prompts that share many answers never meet in one dive or on
back-to-back days. A dive covers at least 5 topics, and neighbouring prompts in a dive have different topics."""
import json, pathlib, random
R = pathlib.Path(__file__).parent; Q = json.loads((R/"src/questions.json").read_text()); ids = [q["id"] for q in Q]
DAYS, GAP, SHARE = 1096, 12, .4
names = {q["id"]: {a["n"] for a in q["answers"]} for q in Q}
near = {a: {b for b in ids if b != a and len(names[a] & names[b]) >= SHARE * min(len(names[a]), len(names[b]))} for a in ids}
FOOD = {"y-food", "y-pizza", "y-break", "y-sweet", "f-boba", "y-bars", "y-cafe", "y-drink"}
JOIN = {"Courses": "Programs", "Graduate studies": "Programs", "Residences": "Housing", "Athletics": "Sports", "History": "People"}
topic = {q["id"]: "Food" if q["id"] in FOOD else JOIN.get(q["cat"], q["cat"]) for q in Q}
cat = {q["id"]: q["cat"] for q in Q}
def order(day, rnd):   # neighbouring prompts get different topics
    for _ in range(200):
        rnd.shuffle(day)
        if all(topic[a] != topic[b] and cat[a] != cat[b] for a, b in zip(day, day[1:])): return day
def plan(seed):
    rnd = random.Random(seed); last = {i: -rnd.randrange(GAP, 25) for i in ids}; out = []
    for d in range(DAYS):
        ban = {x for i in (out[-1] if out else []) for x in near[i] | {i}}
        # Prompts that have waited longest go first. The ones that clash with many others get a head start.
        free = sorted((i for i in ids if d - last[i] >= GAP and i not in ban), key=lambda i: -(d - last[i]) - len(near[i]) * .12 - rnd.random())
        for tries in range(60):
            day = []
            for i in free if not tries else sorted(free, key=lambda i: -(d - last[i]) - rnd.random() * tries * .5):
                if len(day) < 7 and not any(i in near[j] for j in day) and sum(topic[j] == topic[i] for j in day) < 2: day.append(i)
            if len(day) == 7 and len({topic[i] for i in day}) >= 5 and order(day, rnd): break
        else: return None, d
        for i in day: last[i] = d
        out.append(day)
    return out, DAYS
best = 0
for seed in range(400):
    out, d = plan(seed); best = max(best, d)
    if out: break
else: raise SystemExit(f"no schedule found, best run reached day {best}")
use = {i: [d for d, day in enumerate(out) if i in day] for i in ids}
print("schedule: seed", seed, "| days", len(out), "| shortest wait before a repeat", min(b - a for u in use.values() for a, b in zip(u, u[1:])), "| longest", max(b - a for u in use.values() for a, b in zip(u, u[1:])), "| uses per prompt", min(map(len, use.values())), "to", max(map(len, use.values())))
(R/"src/schedule.json").write_text(json.dumps([" ".join(day) for day in out], separators=(",", ":")))
