# Widens short prompts so each one has plenty of answers. Run after bank_clubs.py and before bank_aliases.py.
# Everything here reuses answers from the other bank files, except the few lines passed to parse().
by_id = {q["id"]: q for q in Q}
A = lambda i: [cp(a) for a in by_id[i]["answers"]]
def only(L, test): return [a for a in L if test(a["n"])]
def blend(top, *groups):   # joins lists and names the best-known answers, which come first
    L = merge(*[[dict(a, t=max(1, min(3, a["t"]))) for a in g] for g in groups]); miss = [n for n in top if not any(a["n"].startswith(n) for a in L)]
    assert not miss, miss
    first = [next(a for a in L if a["n"].startswith(n)) for n in top]
    for a in first: a["t"] = 0
    return first + [a for a in L if a not in first]
def widen(id, q, hint, answers, clever, frm=(), slot=None, cat=None, vague=()):
    """Rewrites prompt `id`, or adds it, from the answers of other prompts. `frm` lists the prompts it draws sources and refusals from."""
    parts = [by_id[i] for i in dict.fromkeys([id, *frm]) if i in by_id]; src = []
    for p in parts: src += [s for s in p["sources"] if s not in src]
    ok = {key(x) for a in answers for x in [a["n"], re.sub(r"\(.*?\)", "", a["n"]), *a["a"]]}
    nope = {k: v for p in parts for k, v in p["nope"].items() if key(k) not in ok}
    gone = [k for k in nope if any(key(k) in o.split() for o in ok)]
    vg = [v for v in dict.fromkeys([*(x for p in parts for x in p["vague"]), *vague]) if key(v) not in ok]
    for k in gone: nope.pop(k)
    names = {c: next(a["n"] for a in answers if a["n"].startswith(c)) for c in clever}
    if id not in by_id: Q.append(dict(id=id, slot=slot, cat=cat)); by_id[id] = Q[-1]
    e = by_id[id]; e.update(q=q, hint=hint, sources=src, answers=answers, vague=vg, nope=nope); TOO_CLEVER[id] = list(names.values())
    if cat: e["cat"] = cat
def drop(*ids):
    Q[:] = [q for q in Q if q["id"] not in ids]
    for i in ids: by_id.pop(i)

# ---- buildings and campus
blds = A("buildings")
widen("b-eng", "Name a campus building with an engineering, math or science subject in its name.", "Biology, physics, psychology and similar subjects count. Codes count.",
      blend(["Engineering 7", "Science Teaching Complex"], A("b-eng"), A("b-sci"), only(blds, lambda n: n.startswith("Mathematics"))), ["Engineering 5", "Physics"], ["b-sci"])
widen("b-centre", "Name a campus building with Centre, Complex, Institute, Library or College in its name.", "Full names and building codes both count.",
      blend(["Student Life Centre", "Dana Porter Library"], A("b-centre"), only(blds, lambda n: re.search(r"Library|College", n))), ["Physical Activities Complex"])
widen("k-break", "Name a place on campus to spend a break between classes.", "Study spots, outdoor spots and places to be active all count.",
      blend(["Student Life Centre", "Dana Porter Library", "Davis Centre Library"], A("k-study"), A("k-out"), A("s-place")), ["Arts Quad", "Climbing wall"], ["k-study", "k-out", "s-place"], 0, "Campus")
# ---- programs and co-op
progs = A("programs")
widen("p-env", "Name an undergraduate program in the Faculty of Environment or the Faculty of Health.", "Short forms count.",
      blend(["Kinesiology", "Geography and Environmental Management"], A("p-env"), A("p-health")), ["Planning"], ["p-health"], vague=["environment", "health"])
widen("p-studies", "Name an undergraduate program with Studies, Science or Sciences in its name.", "Short forms count.",
      blend(["Computer Science", "Political Science"], A("p-studies"), only(progs, lambda n: re.search(r"\b(Studies|Sciences?)\b", re.sub(r"\(.*?\)", "", n)))), ["Legal Studies", "Data Science"], ["programs"], vague=["science", "studies"])
stem = {a["n"] for i in ("p-eng", "p-math") for a in A(i)}
widen("p-other", "Name an undergraduate program that isn't in Engineering or Mathematics.", "Any program in Arts, Environment, Health or Science counts.",
      blend(["Biology", "Psychology", "Economics", "Kinesiology"], A("p-arts"), A("p-sci"), A("p-env")), ["Optometry", "Legal Studies"], ["p-arts", "p-sci", "p-env"], 1, "Programs")
widen("p-any", "Name a subject you can study at Waterloo.", "Majors, minors and graduate subjects all count.",
      blend(["Computer Science", "Mathematics", "Biology", "Psychology", "Economics", "Software Engineering"], progs, A("p-minors"), A("p-grad")), ["Astrophysics", "Pure Mathematics"], ["programs"], 1, "Programs")
widen("c-emp", "Name an employer that has hired Waterloo co-op students.", "Companies, banks, hospitals and governments count. Thousands of employers hire co-op students, so some real ones may be missing here.",
      blend(["Google", "Shopify", "Amazon", "Microsoft", "RBC"], A("c-swe"), A("c-any")), ["Bloomberg", "Canadian Space Agency"], ["c-swe", "c-any"], 1, "Co-op")
# ---- food
colleges = only(blds, lambda n: re.search(r"^(St\. Jerome|Conrad Grebel|Renison|United College)", n))
serve = [a for a in blds if code(a) in ("MC", "B1", "EV1", "PHR")]
widen("f-where", "Name a campus building where you can get food or coffee.", "Building names and codes both count.",
      blend(["Student Life Centre", "William G. Davis"], A("f-where"), A("f-tims"), serve, colleges), ["Dana Porter Library", "South Campus Hall"], ["f-tims"])
widen("f-slc", "Name a place to get food in the Student Life Centre or South Campus Hall.", "Food Services locations and Flex Partners both count.",
      blend(["Tim Hortons", "Subway"], A("f-slc"), A("f-sch")), ["Jugo Juice", "Quesada"], ["f-sch"])
widen("f-chain", "Name a restaurant on campus that is a chain or a Flex Partner.", "Flex Partners are separate businesses that accept Flex Dollars.",
      blend(["Tim Hortons", "Starbucks"], A("f-chain"), A("f-flex")), ["Quesada", "Farah Foods"], ["f-flex"])
food = A("y-food"); pickf = lambda names: [cp(next(a for a in food if a["n"] == n)) for n in names.split("|")]
widen("y-burger", "Name a place in Waterloo for burgers, wings or fried chicken.", "Chains, diners and pubs with these on the menu count.",
      blend(["McDonald's", "Mel's Diner", "Harvey's", "Burger King"], pickf("Mel's Diner|McDonald's|Harvey's|Burger King|Wendy's|KFC|A&W|Popeyes|Slap Burgers|Hot Star Large Fried Chicken|bb.q Chicken|THG's Hot Chicken|Church's Texas Chicken|Mary Brown's|Penny's Hot Chicken|Burger Factory|Kajun Chicken & Seafood|Boardwalk Fries Burgers Shakes|WingsUp!|Wild Wing|The WORKS|The Burger's Priest|Roosters Fried Chicken|YUMMY Burgers|Dairy Queen|Swiss Chalet|Boston Pizza|Morty's Pub|Kelseys|Montana's")),
      ["Morty's Pub", "bb.q Chicken"], ["y-food"], 2, "Food", ["burger", "burgers", "wings", "chicken", "fried chicken"])
widen("y-wrap", "Name a place in Waterloo for burritos, tacos, sandwiches, wraps or pitas.", "Shawarma counts too.",
      blend(["Subway", "Burrito Boyz", "Lazeez Shawarma", "Shawerma Plus"], pickf("Subway|Burrito Boyz|Fat Bastard Burrito|Taco Bell|Chipotle|Fresh Burrito|Mucho Burrito|barBurrito|Quesada|Guac Mexi Grill|Los Rolling Tacos|Taco Farm|Don Pablo's Tacos & Tequila|Firehouse Subs|Jersey Mike's|Quiznos|Mr. Sub|Pita Pit|Pita Factory|Philthy Philly's|Meltwich|Bao Sandwich Bar"), A("y-shawarma")),
      ["Pita Factory", "Meltwich"], ["y-food"], 2, "Food", ["burrito", "taco", "tacos", "sandwich", "wrap", "pita", "shawarma"])
widen("f-walk", "Name a place to eat or drink on campus or a short walk from it.", "Residence dining halls count. So do the plazas on University Avenue.",
      blend(["Mel's Diner", "Lazeez Shawarma", "Williams Fresh Café", "Campus Pizza"], A("y-near"), A("f-all")), ["Farah Foods", "Math CnD"], ["y-near", "f-all"], 2, "Food")
by_id["y-sweet"]["answers"].append(dict(pickf("Mel's Diner")[0], t=2))   # desserts and milkshakes are on its menu
# ---- residences, student life
widen("h-live", "Name a residence or apartment building where Waterloo students live.", "On-campus residences, University Colleges and off-campus buildings all count.",
      blend(["Village 1", "Claudette Millar", "ICON"], A("residences"), A("h-off"), A("h-camp")), ["Mackenzie King Village", "Fergus House"], ["residences", "h-off"], 3, "Housing", ["apartment", "residence"])
widen("s-soc", "Name a student society or association at Waterloo.", "Faculty societies and program societies both count. Naming the subject is enough.",
      blend(["Mathematics Society", "Engineering Society"], A("s-soc"), A("s-mathsci"), A("s-arts")), ["Science Society", "Philosophy Society"], ["s-mathsci", "s-arts"])
widen("k-mascot", "Name a mascot, symbol, tradition or legend at Waterloo.", "Faculty and residence ones count. You can name it or describe it.",
      blend(["King Warrior", "Pink Tie"], A("k-mascot"), only(A("y-trad"), lambda n: n not in ("Pink Tie", "The Rigid Tool", "Big Banana"))), ["Porcellino", "Purpling"], ["y-trad"])
teams_ = A("teams"); club_names = {key(a["n"]) for a in A("cl-all")}
SAME = {"UW Blueprint", "UW Concrete Canoe", "Industry 4.0"}   # already in the club list
clubs_all = merge(A("cl-all"), [dict(a, t=max(1, min(3, a["t"] + 1))) for a in teams_ if a["n"] not in SAME])
e = by_id["cl-all"]; e["answers"] = clubs_all; e["hint"] = "Naming the activity is enough. Design teams and Warrior Recreation clubs count."; e["sources"] = e["sources"] + [s for s in by_id["teams"]["sources"] if s not in e["sources"]]
widen("k-group", "Name a student club, design team or society at Waterloo.", "Naming the activity is enough.",
      blend(["WATonomous", "Waterloo Rocketry", "Mathematics Society", "Engineering Society", "Computer Science Club", "Midnight Sun"], clubs_all, A("s-soc")), ["UW Blueprint", "Campus Crusade for Cheese"], ["cl-all", "teams", "s-soc"], 3, "Clubs", ["culture", "social"])
# ---- design teams and sports
pt = lambda s: only(teams_, lambda n: any(n.startswith(x) for x in s.split("|")))
widen("t-soft", "Name a design team that works on software, artificial intelligence, robotics or hardware.", "Teams listed under those categories count.",
      blend(["WATonomous", "Waterloo Rocketry"], A("t-soft"), A("t-hard"), pt("UWASIC|Waterloo Hacker Fab|UW Nanorobotics|WATBOTs|Robotics Team")), ["UW Reality Labs", "Waterloo Aerial Robotics Group"], ["t-hard"])
widen("t-move", "Name a design team that builds a vehicle, boat, aircraft or robot.", "Anything that drives, floats, flies or walks counts.",
      blend(["Waterloo Rocketry", "Midnight Sun"], A("t-move"), pt("WATonomous|Robotics Team|WATBOTs|UW VEX|MedTechRobotics|UW Nanorobotics|UW Concrete Canoe|UW Concrete Toboggan|Formula Nano")), ["UW Orbital", "Waterloo Aerial Robotics Group"], ["teams"])
widen("t-help", "Name a design team focused on civil engineering, health, biotechnology or community impact.", "Outreach and mentorship teams count.",
      blend(["UW Blueprint", "International Genetically"], A("t-help"), A("t-bio"), A("t-civil")), ["Engineers Without Borders", "UW Concrete Toboggan"], ["t-bio", "t-civil"])
def plain(L):   # "Badminton Club" and "Badminton" are one sport
    have = {key(a["n"]) for a in L}; out = []
    for a in L:
        b = re.sub(r"^(University of Waterloo|Women's) | Club$", "", a["n"]); b = re.sub(r" Club$", "", b)
        if b != a["n"] and key(b) in have: continue
        out.append(dict(a, n=b, a=[*a["a"], a["n"]]) if b != a["n"] else a)
    return out
wcl, sp, intra = A("s-wclub"), A("sports"), A("s-intra")
pw = lambda s: only(plain(wcl), lambda n: n in s.split("|"))
allsport = plain(merge(sp, intra, A("s-racket"), A("s-ice"), A("s-ball"), A("s-combat"), only(wcl, lambda n: n != "Warriors Band" and n != "Karate & Jujitsu Club" and n != "Serve Volleyball Club" and n != "Ultimate Club")))
for a in allsport: a["a"] = [x for x in a["a"] if key(x) != key(a["n"])]
assert len({a["n"] for a in allsport}) == len(allsport)
widen("s-any", "Name a sport you can play at Waterloo.", "Varsity, intramural and club sports all count.",
      blend(["Basketball", "Soccer", "Hockey", "Volleyball", "Badminton"], [cp(a) for a in allsport]), ["Rugby", "Fencing"], ["sports", "s-intra", "s-wclub"], 4, "Sports")
pa = lambda s: [cp(next(a for a in allsport if a["n"] == n)) for n in s.split("|")]
widen("s-ball", "Name a sport at Waterloo that uses a ball.", "Varsity, intramural and club sports all count.",
      blend(["Basketball", "Soccer"], A("s-ball"), pa("Table Tennis|Pickleball|Racquetball|Dodgeball|Beach Volleyball|Flag Football|Slo Pitch|Spikeball|Innertube Water Polo|Cricket|Quadball|Ball Hockey|Floorball|Softball")), ["Rugby", "Dodgeball"], ["s-intra"])
widen("s-combat", "Name a racket, combat, ice, snow or water sport you can do at Waterloo.", "Varsity, intramural, club and drop-in sports count.",
      blend(["Hockey", "Badminton", "Swimming and Diving"], A("s-ice"), A("s-racket"), A("s-combat"), pa("Dragon Boat|Artistic Swimming|Ringette|Innertube Water Polo|Underwater Hockey|Lifesaving")), ["Rowing", "Fencing"], ["s-ice", "s-racket"])
# ---- the city
hang = A("y-hang"); ph = lambda s: [cp(next(a for a in hang if a["n"] == n)) for n in s.split("|")]
widen("y-park", "Name a park, trail, market, mall or shopping area in Waterloo Region.", "Kitchener and Cambridge count.",
      blend(["Waterloo Park", "Conestoga Mall"], A("y-park"), A("y-shop"), ph("RIM Park|Uptown Waterloo|The Boardwalk|Belmont Village|St. Jacobs|Downtown Kitchener")), ["Laurel Creek Conservation Area", "Kitchener Market"], ["y-shop"])
widen("y-arts", "Name a museum, gallery, theatre, cinema or fun activity in the Waterloo area.", "Kitchener, Cambridge and Stratford count.",
      blend(["Princess Cinemas", "Bowling"], A("y-arts"), ph("Bowling|Movie theatre (Galaxy, Landmark)|Escape room|Pool hall|Arcade|Karaoke|Skating rink in Uptown|Rock climbing gym|Mini golf|Bingemans|Virtual reality arcade|Pottery studio|Roller skating|iDarts|Cambridge Butterfly Conservatory|Waterloo Central Railway")), ["Canadian Clay and Glass Gallery", "Escape room"], ["y-hang"])
widen("y-fest", "Name a yearly event or festival at the university or in Waterloo Region.", "Student-run events and Kitchener events count.",
      blend(["Oktoberfest", "Hack the North"], A("y-fest"), A("y-event")), ["Christkindl Market", "TEDxUW"], ["y-event"])
GRTU = ["Grand River Transit services", "https://www.grt.ca/en/about-grt/our-services.aspx"]; UWT = ["Waterloo: public transit", U+"sustainable-transportation/getting-to-campus/public-transit"]
bus = parse("""
2|201 iXpress Fischer-Hallman|201; ixpress 201; fischer hallman; 201 bus
2|202 iXpress University|202; ixpress 202; 202 bus; university ixpress
3|203 iXpress Maple Grove|203; ixpress 203; maple grove; 203 bus
3|204 iXpress Highland-Victoria|204; ixpress 204; highland victoria; 204 bus
3|205 iXpress Ottawa|205; ixpress 205; ottawa ixpress; 205 bus
3|206 iXpress Coronation|206; ixpress 206; coronation; 206 bus
2|FlixBus|flix bus; flix
""")
widen("y-ion", "Name an ION stop, a bus route or a transit service in Waterloo Region.", "Local and long-distance services count.",
      blend(["University of Waterloo", "Conestoga"], A("y-ion"), A("y-ride"), bus), ["Research and Technology", "VIA Rail"], ["y-ride"])
by_id["y-ion"]["sources"] += [GRTU, UWT]
rest = [a for a in food if a["n"] not in {b["n"] for b in hang}]
widen("y-hang", "Name a place to hang out off campus in Waterloo Region.", "Parks, malls, restaurants, cafés, bars, museums and activities all count.",
      blend(["Bowling", "Uptown Waterloo", "Waterloo Park", "Conestoga Mall", "Mel's Diner", "Movie theatre", "Molly Bloom's"], hang, rest), ["Board game café", "Princess Cinemas"], ["y-food"])
widen("y-drink", "Name an off-campus place for coffee, tea or bubble tea in the Waterloo area.", "Chains count.",
      blend(["Tim Hortons", "Starbucks", "Chatime", "CoCo Fresh Tea"], A("y-cafe"), A("f-boba")), ["Princess Café", "Machi Machi"], ["y-cafe", "f-boba"], 5, "The city", ["coffee", "bubble tea", "tea"])
# ---- people, faculties and companies
widen("a-parts", "Name a faculty, school, university college or satellite campus of Waterloo.", "All four kinds count.",
      blend(["Faculty of Engineering", "Faculty of Mathematics", "Faculty of Arts"], A("a-parts"), A("a-schools")), ["Renison University College", "Balsillie School"], ["a-schools"])
widen("c-velocity", "Name a Waterloo startup from the Velocity incubator, or a company with a Waterloo connection once valued above $1 billion.", "Companies the university has described either way count.",
      blend(["Faire", "ApplyBoard", "Instacart"], A("c-velocity"), A("c-billion")), ["Avidbots", "PagerDuty"], ["c-billion"])
widen("x-people", "Name a person with a big role in Waterloo's story.", "Presidents, chancellors, University Professors and graduates who founded companies count. A last name is enough.",
      blend(["Vivek Goel", "David Johnston", "Mike Lazaridis", "Feridun Hamdullahpur"], A("leaders"), A("x-found"), A("x-uprof")), ["J. Gerald Hagey", "Michael Litt"], ["leaders", "x-found", "x-uprof"], 6, "People")
hon("h-laws", "Name someone with an honorary Doctor of Laws from Waterloo.", "Think of politicians, authors, broadcasters and business leaders.", lambda a: a["_d"] == "Doctor of Laws", "Hitschmanova", ["David Lloyd Johnston", "Rick Hansen"], ["Berton", "Davis"])
hon("h-new", "Name someone who received an honorary degree from Waterloo in 2010 or later.", "Granted between 2010 and 2026.", lambda a: a["_y"] >= 2010, "Maracle", ["Altman", "Hadfield"], ["Rick Hansen", "Cerf"])
drop("b-sci", "p-health", "c-s4", "c-dual", "f-tims", "f-sch", "f-flex", "f-res", "f-cnd", "h-college", "h-trad", "h-single", "h-uwp", "h-camp", "h-llc", "y-trad", "t-hard", "t-bio", "t-civil",
     "s-racket", "s-ice", "l-pres", "l-chan", "y-shop", "y-event", "y-ride", "a-fac", "c-billion", "x-start")
