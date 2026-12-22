// Rules and answer matching. No browser APIs here, so tests can run it in Node.
const TIERS = [
  { key: 'common',   name: 'Common',            catch: 'Creek Minnow',        pts: 10,  color: '#d9d4c3', vivid: '#ffffff', line: 'One of the first names that comes to mind.' },
  { key: 'clever',   name: 'Too Clever',        catch: 'Smug Sunfish',        pts: 15,  color: '#ffa94d', vivid: '#ff9500', line: 'It feels obscure, but it isn’t quite.' },
  { key: 'uncommon', name: 'Uncommon',          catch: 'Laurel Perch',        pts: 30,  color: '#7fd6a0', vivid: '#38d9ff', line: 'A solid answer.' },
  { key: 'rare',     name: 'Rare',              catch: 'Grand River Pike',    pts: 60,  color: '#ff7f66', vivid: '#ff5c5c', line: 'An uncommon pick. Well done.' },
  { key: 'deep',     name: 'Deep Cut',          catch: 'Midnight Anglerfish', pts: 85,  color: '#c39bff', vivid: '#d68cff', line: 'You know this campus very well.' },
  { key: 'krillion', name: 'One in a Krillion', catch: 'Golden Goose Krill',  pts: 100, color: '#ffd23f', vivid: '#ffee00', line: 'One of the rarest catches on this prompt.' },
];
const ZONES = [
  { m: 0,    name: 'Laurel Creek Shallows' },
  { m: 1000, name: 'SLC Drop-off' },
  { m: 2500, name: 'MC Trench' },
  { m: 4000, name: 'Dana Porter Abyss' },
  { m: 6000, name: 'The Campus Tunnels' },
];
const METRES_PER_POINT = 10;
const SECONDS = 25;

function norm(s) {
  return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
    .replace(/&/g, ' and ').replace(/['’`.]/g, '').replace(/[^a-z0-9]+/g, ' ')
    .replace(/\bcenter\b/g, 'centre').replace(/\btheater\b/g, 'theatre').trim().replace(/\s+/g, ' ');
}
// The guess itself, then versions without filler words ("the", "UW", "team").
function variants(s) {
  const base = norm(s), out = new Set([base]);
  const strip = (x, re) => x.replace(re, ' ').trim().replace(/\s+/g, ' ');
  const a = strip(base, /^(the|a|an)\b/); out.add(a);
  const b = strip(a, /\b(university of waterloo|uwaterloo|uw|waterloo)\b/g); out.add(b);
  const c = strip(b, /\b(building|program|programme|degree|major|honours|honors|bachelor of|design team|student team|team|club|residence|dr|sir|professor)\b/g); out.add(c);
  out.add(strip(a, /\b(building|program|degree|major|design team|team|dr|sir|professor)\b/g));
  const full = { sci: 'science', comp: 'computer', eng: 'engineering', mgmt: 'management', env: 'environmental', lib: 'library', intl: 'international', assoc: 'association', soc: 'society' };
  for (const x of [...out]) out.add(x.split(' ').map(w => full[w] || w).join(' '));                // "comp sci", "mech eng"
  for (const x of [...out]) out.add(strip(x, /\b(in the|at the|inside|in|at)\b/g));   // "tims in SLC"
  return [...out].filter(Boolean);
}
// Edit distance that also counts swapped neighbours as one mistake.
function distance(a, b) {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 0; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
    d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
  }
  return d[a.length][b.length];
}
// short words such as SLC and STC must match exactly, so one building never turns into another
const short = s => s.split(' ').filter(w => w.length < 4).sort().join(' ');
const digits = s => s.replace(/\D/g, '');

// Words people add or leave out: "Phil's pub", "Kinton Ramen restaurant", "Mel's on University".
const EXTRA = new Set('the a an of and at in on by near inside my place places spot restaurant restaurants resto diner cafe cafes coffee shop shops store pub bar grill lounge eatery bakery kitchen house pizzeria pizza food co company inc ltd corp canada street st avenue ave road rd plaza location campus building library lib residence college university centre club clubs association society student students team group uw uwaterloo waterloo kitchener kw ontario sports sport varsity program programme major degree station stop office services service department faculty school institute caf cafeteria mall atrium couches tables basement lobby floor'.split(' '));
// These can be dropped without asking. Any other dropped word shows the matched answer first, so the player can check it.
const SOFT = new Set('the a an of and at in on by near inside my place spot restaurant restaurants resto diner cafe coffee shop store pub bar grill lounge eatery bakery house pizzeria pizza company inc street st avenue ave location campus building residence university college club clubs team uw uwaterloo waterloo program major degree mall'.split(' '));
const SELLS = new Set('burger chicken sushi ramen noodle tea boba donut sandwich sub fry taco wing dessert shawarma kabob kebab burrito poutine pasta steak food breakfast brunch dance trail beach festival'.split(' '));
const stem = w => w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w;
const core = s => s.split(' ').filter(w => !EXTRA.has(w)).map(stem).join(' ');
const joined = s => s.replace(/ /g, '');

function buildIndex(q) {
  const index = new Map(), loose = new Map(), tight = new Map();
  const put = (m, k, a) => { if (!k) return; const cur = m.get(k); if (cur === undefined) m.set(k, a); else if (cur !== a) m.set(k, null); }; // null: two answers share it
  for (const a of q.answers) {
    const keys = new Set([norm(a.n), norm(a.n.replace(/\(.*?\)/g, '')), ...a.a.map(norm)]);
    for (const k of keys) if (k) {
      const cur = index.get(k);
      // A shared last name goes to the better-known person.
      if (!cur || a.t < cur.t) index.set(k, a);
      put(loose, core(k), a); put(tight, joined(k), a);
    }
  }
  return { index, loose, tight, names: q.answers.map(a => [a, [...new Set([a.n, ...a.a].map(x => core(norm(x))).filter(Boolean))].map(x => x.split(' '))]) };
}
// People are matched by full or last name only, so a first name alone never counts.
const isPeople = q => /^(honorary|leaders|h-(math|sci)|l-|x-(uprof|found)|b-person)/.test(q.id);
const near = (a, b) => a === b || (a.length > 5 && b.length > 5 && a[0] === b[0] && !/\d/.test(a + b) && distance(a, b) <= 1);
const allow = n => n >= 14 ? 3 : n >= 10 ? 2 : 1;
function match(q, guess) {
  q.index = q.index || buildIndex(q);
  const { index, loose, tight, names } = q.index, vs = variants(guess);
  if (!vs.length) return { kind: 'empty' };
  const hit = (answer, exact) => ({ kind: 'hit', answer, exact });
  for (const v of vs) if (index.has(v)) return hit(index.get(v), true);
  const first = vs[0], bare = core(first);
  const nope = Object.entries(q.nope).find(([k]) => first === norm(k) || joined(first) === joined(norm(k)));
  if (nope) return { kind: 'nope', text: nope[1] };
  if (q.vague.some(v => vs.includes(norm(v)))) return { kind: 'vague' };
  const t = joined(first).length > 1 && tight.get(joined(first)); if (t) return hit(t, true);   // "tim hortons" and "timhortons", "E 7" and "E7"
  if (bare.length > 1 && !isPeople(q)) { const a = loose.get(bare); if (a) return hit(a, first.length > 3 && !/\d/.test(first) && first.split(' ').every(w => !EXTRA.has(w) || SOFT.has(w) || norm(a.n).split(' ').includes(w))); }
  const words = bare.split(' ').filter(Boolean), all = first.split(' ');
  if (new Set(all).size < all.length) return { kind: 'miss' };   // "goose goose"
  let best = null;
  for (const v of vs) {
    if (v.length < 4) continue;
    for (const [k, a] of index) {
      const max = v.length < 5 || k.length < 5 ? (v.length > 3 && k.length > 4 && v[0] === k[0] ? 1 : 0) : allow(Math.min(v.length, k.length));
      if (Math.abs(k.length - v.length) > max || digits(k) !== digits(v) || short(k) !== short(v)) continue;
      const dist = distance(v, k); if (v[0] !== k[0] && (dist > 1 || k.length < 8)) continue;   // "tennis" is not "Dennis"
      if (dist <= max && (!best || dist < best.dist || (dist === best.dist && a.t < best.answer.t))) best = { dist, answer: a };
    }
  }
  if (best) return hit(best.answer, false);
  // Part of a name: every word typed is in the answer, starting with its first word ("mackenzie", "midnight run").
  if (!isPeople(q) && joined(bare).length > 3 && !/\d/.test(bare)) {
    const found = names.filter(([, forms]) => forms.some(f => near(words[0], f[0]) && words.every(w => f.some(x => near(w, x))))).map(([a]) => a);
    if (found.length === 1) return hit(found[0], false);
    if (found.length > 1) return { kind: 'vague' };
    // The whole name plus a word for what it sells ("harveys burgers").
    const over = SELLS.has(words[words.length - 1]) ? names.filter(([, forms]) => forms.some(f => joined(f.join('')).length > 4 && f.length === words.length - 1 && f.every((x, n) => near(x, words[n])))).map(([a]) => a) : [];
    if (over.length === 1) return hit(over[0], false);
  }
  return { kind: 'miss' };
}
const zoneAt = m => ZONES.filter(z => m >= z.m).pop();
if (typeof module !== 'undefined') module.exports = { TIERS, ZONES, METRES_PER_POINT, SECONDS, norm, match, zoneAt };
