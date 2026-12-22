// Change the name here. The title and shared text use it.
const NAME = 'UW Krillion';
const LEGAL = 'Unofficial fan-made game. Not affiliated with, endorsed by or sponsored by the University of Waterloo or Krillion.';
const $ = id => document.getElementById(id), el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
const load = (k, d) => { try { return JSON.parse(localStorage.getItem('uwk-' + k)) ?? d; } catch { return d; } }, save = (k, v) => { try { localStorage.setItem('uwk-' + k, JSON.stringify(v)); } catch {} };
const fmt = n => Math.round(n).toLocaleString('en-CA');
const GEM = 5;
const BANDS = [[0, 'Shallow water. Plenty of creek left below.'], [151, 'A respectable dive.'], [251, 'Deeper than the SLC lights reach.'], [351, 'You clearly know this campus.'], [451, 'Remarkable. The goose is impressed.']];
let ROUND = [], i = 0, depth = 0, results = [], ends = 0, timer = 0, state = 'home', beepAt = 0, pending = null, run = 0;
const set = Object.assign({ low: false, vivid: false, confirm: true, clear: false }, load('settings', {}));
const blank = { dives: 0, best: 0, total: 0, gems: 0 };
const daily = Object.assign({ ...blank, streak: 0, longest: 0, last: 0 }, load('daily-stats', {})), free = Object.assign({ ...blank }, load('unlimited-stats', {}));
let mode = 'daily', today = 0;
// ---- the daily dive: the same 7 prompts for everyone, changing at midnight in Waterloo
const dayNumber = () => { const [y, m, d] = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Toronto', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()).split('-').map(Number); return Math.round((Date.UTC(y, m - 1, d) - Date.UTC(2026, 11, 21)) / 864e5); }; // Dec 22, 2026 is dive 1
function shuffle(list, seed) { const a = [...list]; let s = seed >>> 0; const rnd = () => { s = (s + 0x6D2B79F5) >>> 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; for (let k = a.length - 1; k > 0; k--) { const j = Math.floor(rnd() * (k + 1)); [a[k], a[j]] = [a[j], a[k]]; } return a; }
function dailyRound(day) { // each group runs through all of its prompts before any comes back
  const pick = [0, 1, 2, 3, 4, 5, 6].map(s => { const ids = QUESTIONS.filter(q => q.slot === s).sort((a, b) => a.id < b.id ? -1 : 1), n = ids.length; return shuffle(ids, s * 7919 + 17)[((day % n) + n) % n]; });
  return shuffle(pick, day * 104729 + 3);
}
const saved = () => { const d = load('daily', null); return d && d.day === dayNumber() && Array.isArray(d.results) && fits(d) ? d : null; };
// A saved dive keeps the prompts it began with. If an update removed one of them, today's dive starts over.
const roundOf = d => d.ids ? d.ids.map(id => QUESTIONS.find(q => q.id === id)) : dailyRound(d.day);
const fits = d => { const r = roundOf(d); return r.length === 7 && r.every(Boolean) && d.results.every((n, k) => n === null || r[k].answers.some(a => a.n === n)); };
// ---- choosing prompts: one from each of the 7 slots, and nothing repeats until its slot runs out
let seen = load('seen', {});
function draw() {
  const round = [];
  for (let s = 0; s < 7; s++) {
    const all = QUESTIONS.filter(q => q.slot === s); let used = (seen[s] || []).filter(id => all.some(q => q.id === id)), left = all.filter(q => !used.includes(q.id));
    if (!left.length) { used = used.slice(-2); left = all.filter(q => !used.includes(q.id)); }
    const q = left[Math.floor(Math.random() * left.length)]; seen[s] = [...used, q.id]; round.push(q);
  }
  save('seen', seen); for (let k = 6; k > 0; k--) { const j = Math.floor(Math.random() * (k + 1)); [round[k], round[j]] = [round[j], round[k]]; } return round;
}
let hat = load('hat', 'captain');
const tint = t => set.vivid ? t.vivid : t.color;

// ---- icons: 11 x 11 pixel grids
const ICON = {
  menu: ['...........', '.#########.', '.#########.', '...........', '...........', '.#########.', '.#########.', '...........', '...........', '.#########.', '.#########.'],
  on: ['.....#.....', '....##...#.', '...###.#..#', '######..#.#', '######..#.#', '######..#.#', '######..#.#', '######..#.#', '...###.#..#', '....##...#.', '.....#.....'],
  off: ['.....#.....', '....##.....', '...###.....', '######.#.#.', '######.#.#.', '######..#..', '######.#.#.', '######.#.#.', '...###.....', '....##.....', '.....#.....'],
  gear: ['....###....', '.#..###..#.', '..#######..', '..##...##..', '####...####', '####...####', '####...####', '..##...##..', '..#######..', '.#..###..#.', '....###....'],
  hat: ['...........', '...#####...', '..#######..', '..#######..', '..#######..', '..#######..', '...........', '..#######..', '###########', '###########', '...........'],
};
const icon = (b, n) => { b.innerHTML = `<svg viewBox="0 0 11 11" aria-hidden="true">${ICON[n].flatMap((r, y) => [...r].map((c, x) => c === '#' ? `<rect x="${x}" y="${y}" width="1.02" height="1.02"/>` : '')).join('')}</svg>`; };
icon($('menu'), 'menu'); icon($('gear'), 'gear'); icon($('hats'), 'hat');
const muteIcon = () => { icon($('mute'), Sound.muted ? 'off' : 'on'); $('mute').setAttribute('aria-label', Sound.muted ? 'Turn sound on' : 'Turn sound off'); }; muteIcon();

document.title = NAME; document.querySelector('h1').textContent = NAME;
document.querySelectorAll('.legal').forEach(e => { e.textContent = LEGAL; });
for (const z of TIERS) { const li = el('li'), c = el('canvas'), a = el('span', '', z.name); Scene.portrait(c, z.key); a.style.color = z.color; li.append(c, a, el('span', '', z.pts)); $('rtiers').append(li); }

// ---- layout
function show(id) { for (const s of ['home', 'play', 'end']) $(s).hidden = s !== id; $('hud').hidden = id !== 'play'; document.body.classList.toggle('playing', id === 'play'); document.body.classList.toggle('ended', id === 'end'); Scene.ruler(id === 'play'); layout(true); }
let roomFor = '', roomY = 0;
function spotFor(h) { // measures the result card once per screen size
  const key = innerWidth + 'x' + Math.round(h); if (key === roomFor || $('play').hidden) return roomY || h * .63; const c = $('reveal'), was = c.hidden, keep = [...c.querySelectorAll('[id]')].filter(e => !e.children.length && e.tagName !== 'CANVAS').map(e => [e, e.textContent]);
  if (was) { c.style.visibility = 'hidden'; c.hidden = false; $('rname').textContent = '“University of Waterloo Climbing Club”'; $('rtier').textContent = 'Common'; $('rpts').textContent = '+10 pts'; $('rline').textContent = 'One of the first names that comes to mind. You caught a Creek Minnow.'; }
  const b = c.getBoundingClientRect().bottom - (window.visualViewport ? visualViewport.offsetTop : 0); if (was) { keep.forEach(([e, x]) => { e.textContent = x; }); c.hidden = true; c.style.visibility = ''; }
  roomFor = key; roomY = Math.max(Math.min(Math.max(h * .63, b + 150), h - 160), b + 80); return roomY;
}
function layout(now) { // keeps the answer box above a phone keyboard
  const v = window.visualViewport, h = v ? v.height : innerHeight, top = v ? v.offsetTop : 0;
  document.documentElement.style.setProperty('--vh', h + 'px'); document.documentElement.style.setProperty('--top', top + 'px');
  document.body.classList.toggle('tight', h < 560 && !$('play').hidden);
  // One spot for the submarine through the whole dive: below the cards and above the button. A phone keyboard is the only thing that moves it.
  const room = spotFor(h), y = !$('home').hidden ? top + h * .56 : (state === 'ask' || state === 'wait') && h < 560 ? top + h * .7 : top + room;
  Scene.setAnchor(y / innerHeight, now === true);
}
if (window.visualViewport) { visualViewport.addEventListener('resize', layout); visualViewport.addEventListener('scroll', layout); } addEventListener('resize', layout);
function toast(s) { $('toast').textContent = s; $('toast').classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(() => $('toast').classList.remove('on'), 2200); }

// ---- dialogs
const open = d => { d.showModal(); d.querySelector('h2').focus(); d.scrollTop = 0; };
document.querySelectorAll('dialog').forEach(d => { d.querySelector('.x').onclick = () => d.close(); d.addEventListener('click', e => { if (e.target === d) d.close(); }); });
const MENU = [['Daily Dive', () => home()], ['Unlimited', () => begin('unlimited')], ['My dives', myDives], ['Settings', () => openSettings()], ['Wardrobe', () => openHats()], ['FAQ', faq]];
$('menu').onclick = () => { $('mgrid').replaceChildren(...MENU.map(([n, f], k) => { const b = el('button', k ? '' : 'on', n); b.type = 'button'; b.onclick = () => { $('dmenu').close(); f(); }; return b; })); open($('dmenu')); };
function info(title, nodes) { $('h1i').textContent = title; $('ibody').replaceChildren(...nodes); open($('dinfo')); }
function myDives() {
  const list = rows => { const d = el('dl'); for (const [a, b] of rows) d.append(el('dt', '', a), el('dd', '', b)); return d; }, base = s => [['Dives finished', s.dives], ['Deepest dive', fmt(s.best) + 'm'], ['Average dive', fmt(s.dives ? s.total / s.dives : 0) + 'm'], ['One in a Krillion finds', s.gems]];
  info('My dives', [el('h3', '', 'Daily Dive'), list([['Current streak', streak()], ['Longest streak', daily.longest], ...base(daily)]), el('h3', '', 'Unlimited'), list(base(free))]);
}
function faq() { info('FAQ', [['Where do the answers come from?', 'Mostly official University of Waterloo web pages, such as the campus map, program list and Food Services locations. Off-campus places come from Overture Maps, an open map dataset, and some food, housing and city prompts use other local listings.'], ['How is rarity decided?', 'By hand. The tiers are a best guess and are still being reviewed.'], ['Why wasn’t my answer recognized?', 'The game accepts nicknames, missing words and small spelling mistakes, but the answer may be missing from its list. Clubs, restaurants and co-op employers change often, so those lists are the most likely to have gaps.'], ['How do the two modes work?', `The Daily Dive gives everyone the same 7 prompts and changes at midnight, Waterloo time. You get one try a day, and it counts toward your streak. Unlimited uses all ${QUESTIONS.length} prompts in the question bank, and you can play it as often as you like.`], ['Will I see the same prompts again?', 'Each dive takes one prompt from each of 7 groups. In Unlimited, a prompt only comes back once you’ve seen all or nearly all of its group.'], ['How do I unlock hats?', 'Finish the Daily Dive several days in a row. Hats stay unlocked if your streak ends.'], ['Where does the score curve come from?', 'It’s an estimate. It shows what a typical spread of scores would look like. Comparing you with real players needs a server that collects scores, and the game doesn’t have one yet.'], ['What is “Too Clever”?', 'An answer that feels obscure, although many people think of it.'], ['Is this official?', 'No. It is a fan project inspired by Krillion (krillion.io), which is made by someone else.']].flatMap(([q, a]) => [el('h3', '', q), el('p', '', a)])); }
const SETTINGS = [['low', 'Low-power mode', 'Fewer background animations.'], ['vivid', 'Colourblind mode', 'Brighter tier colours that are easier to tell apart.'], ['confirm', 'Answer corrections', 'Shows a corrected spelling before scoring. Off accepts it right away.'], ['clear', 'Clear rejected entries', 'Empties the answer box after a failed try.']];
function apply() { Scene.low(set.low); document.body.classList.toggle('lowp', set.low); Scene.dress(hat); }
function openSettings() { $('slist').replaceChildren(...SETTINGS.map(([k, n, d]) => { const r = el('div', 'set'), l = el('div'), b = el('button'); l.append(el('b', '', n), el('small', '', d)); b.type = 'button'; b.setAttribute('role', 'switch'); b.setAttribute('aria-label', n); const draw = () => { b.textContent = set[k] ? 'On' : 'Off'; b.setAttribute('aria-checked', set[k]); }; b.onclick = () => { set[k] = !set[k]; save('settings', set); apply(); draw(); }; draw(); r.append(l, b); return r; })); open($('dset')); }
const HATS = [['captain', 'Captain', 0], ['toque', 'Toque', 5], ['hardhat', 'Hard hat', 14], ['grad', 'Grad cap', 30]];
const owned = k => HATS.some(h => h[0] === k && daily.longest >= h[2]);
if (!owned(hat)) hat = 'captain';
function openHats() { $('hgrid').replaceChildren(...HATS.map(([k, n, s]) => { const b = el('button', k === hat ? 'on' : ''), c = el('canvas'); b.type = 'button'; b.setAttribute('aria-pressed', k === hat); Scene.hatPicture(c, k); b.append(c, n, el('small', '', !s ? 'Yours from the start' : owned(k) ? 'Unlocked' : `${s}-day streak`)); b.disabled = !owned(k); b.onclick = () => { hat = k; save('hat', k); apply(); $('hgrid').querySelectorAll('button').forEach(x => { x.classList.toggle('on', x === b); x.setAttribute('aria-pressed', x === b); }); }; return b; })); open($('dhat')); }
$('gear').onclick = openSettings; $('hats').onclick = openHats;

// ---- the dive
const hud = m => { $('depth').textContent = fmt(m) + 'm'; };
function pips() { $('pips').replaceChildren(...ROUND.map((_, n) => { const e = el('i'), r = results[n]; if (r) e.style.background = r.tier ? tint(r.tier) : '#5b5a50'; else if (n === i) e.className = 'now'; return e; })); $('count').textContent = `Prompt ${i + 1} of ${ROUND.length}`; }
const points = () => results.reduce((s, r) => s + r.pts, 0);
function countUp(a, b) { const s = performance.now(), id = run; (function f(n) { if (id !== run) return; const k = set.low ? 1 : Math.min(1, (n - s) / 700); $('score').textContent = Math.round(a + (b - a) * k); if (k < 1) requestAnimationFrame(f); })(s); }
const streak = () => dayNumber() - daily.last <= 1 ? daily.streak : 0; // a missed day ends it
function home() {
  run++; clearInterval(timer); state = 'home'; mode = 'daily'; Scene.reset(); show('home'); const d = saved(), n = streak();
  $('begin').textContent = !d ? '▼ Begin descent ▼' : d.results.length < 7 ? '▼ Resume your dive ▼' : 'See today’s results'; $('dayno').textContent = `Daily Dive #${dayNumber()}`;
  $('streak').textContent = d && d.results.length === 7 && daily.last === d.day ? `Done for today · streak ${n}` : `Daily streak ${n}`;
}
function begin(m) {
  run++; clearInterval(timer); Sound.start(); mode = m; results = []; depth = 0; i = 0; Scene.reset(); hud(0); $('score').textContent = 0;
  if (m === 'daily') {
    const d = saved(); today = dayNumber(); ROUND = d ? roundOf(d) : dailyRound(today);
    if (d) d.results.slice(0, 7).forEach((n, k) => { const a = ROUND[k].answers.find(x => x.n === n) || null, tier = a && TIERS[a.t]; results.push({ a, tier, pts: tier ? tier.pts : 0 }); });
    i = results.length; depth = points() * METRES_PER_POINT; hud(depth); $('score').textContent = points();
    if (i === ROUND.length) return over(); if (depth) { let m = 0; Scene.goto(depth, results.filter(r => r.pts).map(r => ({ m: m += r.pts * METRES_PER_POINT, c: tint(r.tier) }))); }
  } else ROUND = draw();
  state = 'wait'; show('play'); prompt();
}
const keep = () => { if (mode === 'daily') save('daily', { day: today, ids: ROUND.map(q => q.id), results: results.map(r => r.a ? r.a.n : null) }); };
function prompt() {
  const q = ROUND[i], id = run; state = 'wait'; pending = null; Scene.clear(); Sound.prompt(); pips(); layout();
  $('reveal').hidden = true; $('next').hidden = true; $('form').hidden = true; $('msg').textContent = ''; $('wait').hidden = false;
  $('qpanel').hidden = true; void $('qpanel').offsetWidth; $('qpanel').hidden = false;
  $('cat').textContent = q.cat; $('prompt').textContent = q.q; $('hint').textContent = q.hint; $('prompt').focus({ preventScroll: true });
  let n = 3; (function count() { if (id !== run || state !== 'wait') return; if (!n) return ask(); $('wait').textContent = `diving · the clock starts in ${n--}`; setTimeout(count, 800); })();
}
function ask() {
  state = 'ask'; $('wait').hidden = true; $('form').hidden = false; $('guess').value = ''; $('guess').focus(); $('form').classList.remove('low');
  ends = performance.now() + SECONDS * 1000; beepAt = 6; clearInterval(timer); timer = setInterval(tick, 100); tick(); layout();
}
function tick() {
  const left = Math.max(0, (ends - performance.now()) / 1000); $('secs').textContent = Math.ceil(left); $('air').firstChild.style.width = left / SECONDS * 100 + '%';
  $('form').classList.toggle('low', left <= 6); if (left <= beepAt && left > .3) { Sound.beep(); beepAt -= 1.7; }
  if (left <= 0) pending ? dive(pending) : nothing();
}
function guess(e) {
  e.preventDefault(); if (state !== 'ask') return; const text = $('guess').value.trim(); if (!text) return; Sound.blip();
  const r = match(ROUND[i], text), m = $('msg');
  if (r.kind === 'hit') {
    if (r.exact || !set.confirm || pending === r.answer) return dive(r.answer);
    pending = r.answer; m.replaceChildren(`“${text}” → `, el('b', '', `“${r.answer.n}”`), el('small', '', 'dive again to confirm, or edit')); $('guess').value = r.answer.n; return;
  }
  pending = null;
  m.textContent = r.kind === 'nope' ? r.text : r.kind === 'vague' ? `“${text}” is too broad. Be more specific.` : `“${text}”: the goose doesn’t know it. Try again.`;
  setTimeout(() => Sound.honk(), 90); Scene.honk(); if (set.clear) $('guess').value = ''; else $('guess').select(); $('form').classList.remove('shake'); void $('form').offsetWidth; $('form').classList.add('shake');
}
$('guess').addEventListener('input', () => { if (pending) { pending = null; $('msg').textContent = ''; } });
function dive(a) {
  clearInterval(timer); state = 'dive'; const id = run, tier = TIERS[a.t], start = depth, was = points(); depth += tier.pts * METRES_PER_POINT;
  $('guess').blur(); $('qpanel').hidden = true; $('form').hidden = true; $('msg').textContent = ''; layout(); Sound.launch();
  let short = a.n.replace(/ \(.*?\)$/, '');
  Scene.drop({ m: depth, label: `“${short}” ▼`, color: tint(tier), seconds: [1.9, 1.6, 1.6, 1.8, 2.3, 2.6][a.t], even: a.t === 0, move: hud,
    tiers: TIERS.map((t, n) => ({ m: start + t.pts * METRES_PER_POINT, n: t.name, p: t.pts, c: tint(t), k: n })),
    line: l => { if (l.k < a.t) Sound.line(l.k); },
    done: () => { if (id !== run) return; results.push({ a, tier, pts: tier.pts }); keep(); Sound.land(a.t); Scene.slam(tint(tier), tier.pts); Scene.cheer(tint(tier), [6, 8, 14, 24, 40, 70][a.t]); countUp(was, points()); reveal(tier, `“${a.n}”`, `+${tier.pts} pts · sink ${fmt(tier.pts * METRES_PER_POINT)}m`, `${tier.line} You caught a ${tier.catch}.`); } });
}
function nothing() { clearInterval(timer); const text = $('guess').value.trim(); state = 'dive'; $('guess').blur(); $('qpanel').hidden = true; $('form').hidden = true; $('msg').textContent = ''; Sound.fail(); results.push({ a: null, tier: null, pts: 0 }); keep(); Scene.rest(); reveal(null, text ? `“${text}”` : 'No answer', '+0 pts', `The air ran out. ${ROUND[i].answers.reduce((a, b) => b.t < a.t ? b : a).n} would have counted.`); }
function reveal(tier, name, pts, line) {
  state = 'reveal'; pips(); Scene.portrait($('rart'), tier && tier.key); $('rtier').textContent = tier ? tier.name : 'Nothing landed'; $('rtier').style.color = tier ? tint(tier) : '#ffb199';
  $('rname').textContent = name; $('rpts').textContent = pts; $('rline').textContent = line; $('reveal').hidden = false; $('next').hidden = false; $('next').textContent = i === ROUND.length - 1 ? 'See results ▼' : 'Descend ▼'; $('rtier').focus({ preventScroll: true }); layout();
}
function next() { if (state !== 'reveal') return; if (++i < ROUND.length) prompt(); else over(); }
function record() {
  const s = mode === 'daily' ? daily : free; s.dives++; s.total += depth; s.best = Math.max(s.best, depth); s.gems += results.filter(r => r.a && r.a.t === GEM).length;
  if (mode === 'daily') { s.streak = s.last === today - 1 ? s.streak + 1 : 1; s.longest = Math.max(s.longest, s.streak); s.last = today; }
  save(mode + '-stats', s);
}
// ---- the score curve. ODDS is an assumed chance of each result on one prompt: [points, chance].
// To use real scores later, replace SPREAD with counts of players at 0, 5, 10 ... 700 points.
const ODDS = [[0, .08], [10, .17], [15, .1], [30, .24], [60, .23], [85, .15], [100, .03]];
const SPREAD = (() => { let d = [1]; for (let n = 0; n < 7; n++) { const e = Array(d.length + 20).fill(0); d.forEach((v, k) => ODDS.forEach(([p, c]) => { e[k + p / 5] += v * c; })); d = e; } return d; })();
const SMOOTH = SPREAD.map((_, k) => { let v = 0, w = 0; for (let j = -9; j <= 9; j++) { const q = Math.exp(-j * j / 28); if (SPREAD[k + j] != null) { v += SPREAD[k + j] * q; w += q; } } return v / w; });
const below = p => Math.round(100 * SPREAD.reduce((s, v, k) => s + (k * 5 < p ? v : k * 5 === p ? v / 2 : 0), 0));
function bell(pts) {
  const box = $('bell'), w = Math.max(260, box.clientWidth), top = Math.max(...SMOOTH), X = p => 14 + p / 700 * (w - 28), Y = p => 150 - SMOOTH[Math.round(p / 5)] / top * 128, line = (a, b) => { let d = ''; for (let p = a; p <= b; p += 5) d += `${d ? 'L' : 'M'}${X(p).toFixed(1)} ${Y(p).toFixed(1)}`; return d; };
  const area = (a, b) => `${line(a, b)}L${X(b)} 150L${X(a)} 150Z`;
  box.innerHTML = `<svg viewBox="0 0 ${w} 184" role="img" aria-label="Estimated spread of scores from 0 to 700, with your score of ${pts} marked"><defs><linearGradient id="bg1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fd0e6" stop-opacity=".62"/><stop offset="1" stop-color="#6fd0e6" stop-opacity=".08"/></linearGradient></defs>
    <path d="${area(0, 700)}" fill="#6fd0e6" opacity=".09"/><path d="${area(0, pts)}" fill="url(#bg1)"/><path d="M${X(0)} 150H${X(700)}" stroke="#5d7f8e" stroke-width="1.5"/>${[0, 100, 200, 300, 400, 500, 600, 700].map(p => `<path d="M${X(p)} 150v6" stroke="#5d7f8e" stroke-width="1.5"/>${Math.abs(X(p) - X(pts)) < 32 || (w < 460 && p % 200 && p !== 700) || (w < 460 && p === 600) ? '' : `<text x="${X(p)}" y="174" text-anchor="middle">${p}</text>`}`).join('')}
    <path class="crv" d="${line(0, 700)}" fill="none" stroke="#6fd0e6" stroke-width="2.5" stroke-linejoin="round"/><g id="probe" visibility="hidden"><path stroke="#d9f3f8" stroke-dasharray="3 3"/><circle r="4" fill="#d9f3f8"/></g>
    <path d="M${X(pts)} 150V${Y(pts)}" stroke="#ff6b8f" stroke-width="2.5"/><circle cx="${X(pts)}" cy="${Y(pts)}" r="6" fill="#ff6b8f" stroke="#0a1622" stroke-width="2"/><text class="you" x="${Math.min(w - 16, Math.max(16, X(pts)))}" y="174" text-anchor="middle">YOU</text></svg>`;
  const say = p => `Better than about ${Math.min(99, below(p))}% of dives`, base = () => { $('bellsay').textContent = say(pts); probe.setAttribute('visibility', 'hidden'); }, probe = box.querySelector('#probe');
  box.onpointermove = e => { const r = box.getBoundingClientRect(), p = Math.max(0, Math.min(700, Math.round(((e.clientX - r.left) / r.width * w - 14) / (w - 28) * 140) * 5)); probe.setAttribute('visibility', 'visible'); probe.firstChild.setAttribute('d', `M${X(p)} 150V${Y(p)}`); probe.lastChild.setAttribute('cx', X(p)); probe.lastChild.setAttribute('cy', Y(p)); $('bellsay').textContent = `A score of ${p}: better than about ${Math.min(99, below(p))}%`; };
  box.onpointerleave = box.onpointercancel = base; base();
}
addEventListener('resize', () => { if (state === 'end') bell(points()); });
function over() {
  state = 'end'; Scene.clear(); show('end'); Sound.finish(); const pts = points(); if (mode !== 'daily' || daily.last !== today) record();
  $('etotal').textContent = pts; $('edeep').textContent = `-${fmt(depth)}m`; $('ezone').textContent = zoneAt(depth).name;
  const pic = t => { const c = el('canvas'); Scene.portrait(c, t && t.key); return c; };
  $('elog').replaceChildren(...[0, 25, 50, 75, 100].map(v => { const g = el('div', 'g'); g.style.top = v * 1.78 + 'px'; g.append(el('span', '', v ? '-' + v : '0m')); return g; }), ...results.map((r, n) => { const c = el('div', 'c'), l = el('i'), p = pic(r.tier), k = r.tier ? tint(r.tier) : 'transparent'; l.style.height = r.pts + '%'; l.style.background = `linear-gradient(transparent, ${k})`; p.style.setProperty('--c', k); p.style.top = r.pts + '%'; c.append(l, p, el('span', '', n + 1)); return c; }));
  bell(pts); const at = BANDS.filter(b => pts >= b[0]).pop();
  $('ebands').replaceChildren(...BANDS.map((b, n) => { const li = el('li', b === at ? 'on' : ''), z = TIERS[[0, 2, 3, 4, 5][n]], r = el('span', '', n === BANDS.length - 1 ? b[0] + '+' : `${b[0]}-${BANDS[n + 1][0] - 1}`), p = pic(z); r.style.color = tint(z); p.style.setProperty('--c', tint(z)); li.append(p, r, el('span', '', b[1])); return li; }));
  $('elist').replaceChildren(...results.map((r, n) => { const q = ROUND[n], d = el('details'), h = el('summary'), m = el('span'), v = el('span', '', r.pts), all = el('div', 'all'); m.append(el('small', '', q.q), r.a ? r.a.n : 'No answer'); v.style.color = r.tier ? tint(r.tier) : '#c4c1ae'; h.append(pic(r.tier), m, v); d.append(h, all);
    d.ontoggle = () => { if (!d.open || all.firstChild) return; for (let t = GEM; t >= 0; t--) { const p = el('p'), b = el('b', '', `${TIERS[t].name} (${TIERS[t].pts}): `); b.style.color = tint(TIERS[t]); p.append(b, q.answers.filter(x => x.t === t).map(x => x.n).join(', ')); all.append(p); } }; return d; }));
  $('emode').textContent = mode === 'daily' ? `Daily Dive #${today} complete` : 'Unlimited dive complete'; $('again').textContent = mode === 'daily' ? 'Play Unlimited' : 'Dive again'; const b = mode === 'daily' ? daily : free, avg = b.dives ? b.total / b.dives / 10 : 0;
  $('ebook').textContent = (mode === 'daily' ? `Streak ${streak()} · ` : '') + `Played ${b.dives} · Average ${fmt(avg)} · Best ${fmt(b.best / 10)}` + (mode === 'daily' ? '. A new dive opens at midnight, Waterloo time.' : '');
  $('end').querySelector('.scroll').scrollTop = 0; $('etotal').focus({ preventScroll: true });
}
async function copy(btn, text) { let ok = false; try { await navigator.clipboard.writeText(text); ok = true; } catch { const a = el('textarea'); a.value = text; document.body.append(a); a.select(); try { ok = document.execCommand('copy'); } catch {} a.remove(); } toast(ok ? 'Copied. Paste it anywhere.' : 'Copying is blocked here.'); }
const EMOJI = ['⬜', '🟧', '🟩', '🟥', '🟪', '🟨'];
const shareText = () => `${NAME} ${mode === 'daily' ? 'Daily Dive #' + today : 'Unlimited'}\n${results.map(r => r.a ? EMOJI[r.a.t] : '⬛').join('')}\n${fmt(depth)}m · ${points()}/700\n${LEGAL}`;
$('begin').onclick = () => begin('daily'); $('unlimited').onclick = $('again').onclick = () => begin('unlimited'); $('form').onsubmit = guess; $('next').onclick = next;
$('how').onclick = () => { const h = $('howto'); h.hidden = !h.hidden; $('how').setAttribute('aria-expanded', !h.hidden); $('how').textContent = (h.hidden ? '▸' : '▾') + ' How to play'; };
$('share').onclick = () => copy($('share'), shareText());
$('mute').onclick = () => { Sound.start(); Sound.toggle(); muteIcon(); if (state === 'ask') $('guess').focus(); };
$('sea').addEventListener('pointerdown', e => { if (Scene.near(e.clientX, e.clientY)) { Sound.start(); Sound.honk(); Scene.honk(); } });
addEventListener('keydown', e => { if (e.key === 'Enter' && state === 'reveal' && e.target.tagName !== 'BUTTON' && !document.querySelector('dialog[open]')) { e.preventDefault(); next(); } });
apply(); home();
