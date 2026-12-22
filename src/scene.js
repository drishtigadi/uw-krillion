// Pixel-art world. Positions use units of PX screen pixels, and each unit holds FINE x FINE real pixels.
// World y = 0 is the creek surface.
const Scene = (() => {
  const cv = document.getElementById('sea'), ov = document.getElementById('over'), o = ov.getContext('2d');
  let g = cv.getContext('2d', { alpha: false });
  const motion = matchMedia('(prefers-reduced-motion: reduce)'), calm = { low: false, get matches() { return this.low || motion.matches; } };
  const PX = 3, FINE = 2, PPM = 0.75;               // world pixels per metre
  let W = 0, H = 0, t = 0, last = 0, dpr = 1, hat = 'captain', lines = [], tag = null, landed = null, shake = 0, wash = null, ruler = false, spot = [0, 0];
  let cam = null, camFrom = 0, loose = true, trail = [], depth = 0, from = 0, to = 0, moveT = 1, moveD = 1, flat = false, onMove = null, onDone = null, onLine = null, aim = .6;
  let skyline = null, rock = new Map(), anchor = .6, honkUntil = 0, happyUntil = 0, bubbles = [], sparks = [];
  const R = (c, x, y, w, h) => { g.fillStyle = c; const a = Math.round(x * FINE), b = Math.round(y * FINE); g.fillRect(a / FINE, b / FINE, (Math.round((x + w) * FINE) - a) / FINE, (Math.round((y + h) * FINE) - b) / FINE); };
  const put = (c, x, y) => g.drawImage(c, Math.round(x * FINE) / FINE, Math.round(y * FINE) / FINE, c.width / FINE, c.height / FINE);
  const hash = n => { const s = Math.sin(n * 127.1) * 43758.5453; return s - Math.floor(s); };
  const mix = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const css = c => `rgb(${c[0]},${c[1]},${c[2]})`;
  const ramp = (stops, v) => { for (let i = 1; i < stops.length; i++) if (v <= stops[i][0]) { const [a, ca] = stops[i - 1], [b, cb] = stops[i]; return mix(ca, cb, Math.max(0, (v - a) / (b - a))); } return stops[stops.length - 1][1]; };
  const WATER = [[0, [62, 128, 118]], [500, [36, 100, 100]], [1500, [22, 72, 82]], [2800, [15, 48, 64]], [4300, [11, 29, 47]], [6000, [9, 16, 30]], [7600, [6, 9, 18]]];
  const ROCK = [[0, [70, 74, 46]], [900, [44, 62, 54]], [2500, [34, 45, 52]], [4300, [22, 28, 42]], [6000, [34, 24, 28]], [7600, [24, 17, 22]]];
  const SKY = [[0, [240, 176, 92]], [70, [236, 150, 88]], [150, [178, 112, 104]], [260, [92, 88, 116]]];

  function resize() { W = Math.ceil(innerWidth / PX); H = Math.ceil(innerHeight / PX); cv.width = W * FINE; cv.height = H * FINE; cv.style.width = W * PX + 'px'; cv.style.height = H * PX + 'px'; g.setTransform(FINE, 0, 0, FINE, 0, 0); g.imageSmoothingEnabled = false; skyline = null; rock = new Map(); dpr = Math.min(2, devicePixelRatio || 1); ov.width = innerWidth * dpr; ov.height = innerHeight * dpr; }
  addEventListener('resize', resize); resize();

  // ---- creatures and the submarine come from sprites.js
  function creature(key, x, y, flip) { const c = Sprites.fish(key); if (!flip) return put(c, x, y); g.save(); g.translate(Math.round(x * FINE) / FINE + c.width / FINE, Math.round(y * FINE) / FINE); g.scale(-1, 1); g.drawImage(c, 0, 0, c.width / FINE, c.height / FINE); g.restore(); }
  function portrait(c, key) {
    const x = c.getContext('2d'); c.width = 64; c.height = 38; x.clearRect(0, 0, 64, 38);
    if (!key) { x.strokeStyle = '#9fc9c2'; [[20, 25, 6], [35, 14, 8], [47, 27, 4], [49, 7, 3]].forEach(([a, b, r]) => { for (let i = 0; i < 40; i++) { x.fillStyle = i > 20 && i < 30 ? '#ffffff' : '#9fc9c2'; x.fillRect(Math.round(a + Math.cos(i / 6.4) * r), Math.round(b + Math.sin(i / 6.4) * r), 1, 1); } }); return; }
    const f = Sprites.fish(key); x.drawImage(f, (64 - f.width) >> 1, (38 - f.height) >> 1);
  }
  function glow(x, y, r, c, a) { const f = g.createRadialGradient(x, y, 0, x, y, r); f.addColorStop(0, c); f.addColorStop(1, c + '00'); g.globalAlpha = a; g.fillStyle = f; g.fillRect(x - r, y - r, r * 2, r * 2); g.globalAlpha = 1; }
  function ellipse(cx, cy, rx, ry, f) { for (let y = -ry; y <= ry; y += .5) { const w = rx * Math.sqrt(Math.max(0, 1 - (y * y) / (ry * ry + .01))); f(cx - w, cy + y, w * 2, y); } }
  function sub(x, y, moving) {
    const still = calm.matches, honk = t < honkUntil, happy = t < happyUntil, bob = happy && !still ? Math.sin(t * 16) : 0;
    const c = Sprites.sub({ hat, honk, happy, blink: t % 4 < .14, dark: depth > 3000, prop: still ? 0 : Math.floor(t * (moving ? 22 : 7)) % 4 });
    if (depth > 2600) glow(x + 3, y - 20, 62, '#ffe9a0', .16 * Math.min(1, (depth - 2600) / 1500));
    put(c, x - Sprites.OX / FINE, y - Sprites.OY / FINE + bob);
    if (honk) { const hx = x + 17, hy = y - 57; R('#1d1a17', hx - 4, hy - 4, 40, 18); R('#1d1a17', hx - 5, hy - 3, 42, 16); R('#1d1a17', hx, hy + 14, 5, 3); R('#fffbe9', hx - 4, hy - 3, 40, 16); R('#e4dcc4', hx - 4, hy + 11.5, 40, 1.5); R('#fffbe9', hx + 1, hy + 13, 3, 2.5); HONK.forEach((r, j) => { for (let i = 0; i < r.length; i++) if (r[i] === '#') R('#1d1a17', hx + i * 2, hy + j * 2, 2, 2); }); }
  }
  const HONK = ['#.#.###.#..#.#.#', '#.#.#.#.##.#.#.#', '###.#.#.#.##.##.', '#.#.#.#.#..#.#.#', '#.#.###.#..#.#.#'];

  // ---- scenery
  function sky(s) { // s = screen y of the surface
    const f = g.createLinearGradient(0, s, 0, s - 300); for (const [d, c] of SKY) f.addColorStop(Math.min(1, d / 300), css(c)); g.fillStyle = f; g.fillRect(0, 0, W, s);
    const sx = Math.round(W * .2), sy = s - 48; glow(sx, sy, 60, '#ffe3a0', .5);
    ellipse(sx, sy, 13, 13, (a, b, w) => R('#ffe3a0', a, b, w, .5)); ellipse(sx, sy, 11, 11, (a, b, w, j) => R(j < -3 ? '#fffbe6' : '#fff1c2', a, b, w, .5));
    for (let i = 0; i < 6; i++) { const c = Sprites.cloud(i % 4), cw = c.width / FINE; put(c, ((hash(i + 9) * (W + 100) + (calm.matches ? 0 : t * (1 + hash(i + 3)))) % (W + 100)) - cw, s - 92 - i * 23); }
    const fx = calm.matches ? W * .7 : W + 30 - ((t * 9) % (W + 80)); // geese in formation
    for (let i = -3; i <= 3; i++) { const up = Math.sin(t * 7 + i), x = fx + Math.abs(i) * 7, y = s - 108 + i * 4.5; R('#2b2320', x - 2, y - .5, 3, .5); R('#2b2320', x, y, 4, 1); R('#4a3a30', x + 1, y + 1, 2.5, .5); for (let k = 0; k < 4; k++) R('#2b2320', x + 1 + k * .3, y - up * k * .9, 1.5, 1); }
    if (!skyline) skyline = buildSkyline(); g.drawImage(skyline, 0, s - 62, W, 70);
  }
  function buildSkyline() { // drawn once per screen size
    const k = document.createElement('canvas'); k.width = W * FINE; k.height = 70 * FINE; const was = g, s = 62; g = k.getContext('2d'); g.setTransform(FINE, 0, 0, FINE, 0, 0); g.imageSmoothingEnabled = false;
    const c = Math.round(W * .64);
    for (let x = 0; x < W; x += 1) { const h = 10 + Math.sin(x * .05) * 3 + Math.sin(x * .13 + 2) * 2 + hash(x) * 1.5; R('#8d5f56', x, s - h, 1, h); }                       // far trees
    for (let x = -8; x < W; x += 9) put(Sprites.tree((hash(x + 40) * 4) | 0), x + hash(x) * 5, s - 21 - hash(x + 5) * 3);
    tower(c, s, 34, 46, '#d8c7a8', '#8a755e');                                                                                                                              // library tower
    R('#b5a28a', c - 62, s - 25, 50, 25); R('#d3c2a6', c - 63, s - 26, 52, 1.5); R('#8c7a66', c - 14, s - 24, 2, 24); for (let i = 0; i < 4; i++) { R('#463a36', c - 60, s - 21.5 + i * 5.5, 45, 2.5); for (let j = 0; j < 15; j++) { R('#a08d78', c - 60 + j * 3, s - 21.5 + i * 5.5, .5, 2.5); if (hash(i * 17 + j) > .55) R('#ffd98a', c - 59 + j * 3, s - 21 + i * 5.5, 1.5, 1.5); } } // long maths-style block
    R('#9b5b42', c + 42, s - 18, 34, 18); R('#c07a58', c + 41, s - 19, 36, 1); for (let y = 0; y < 17; y += 1.5) for (let x = 0; x < 33; x += 3) R('#8a4d38', c + 42.5 + x + (y % 3 ? 1.5 : 0), s - 17 + y, 2, .5); for (let i = 0; i < 6; i++) { R('#5d3326', c + 44.5 + i * 5, s - 13.5, 4, 5); R('#ffd98a', c + 45 + i * 5, s - 13, 3, 4); R('#c9924e', c + 46.5 + i * 5, s - 13, .5, 4); }
    for (let x = -6; x < W; x += 21) if (hash(x + 3) > .35) put(Sprites.tree((hash(x + 11) * 4) | 0), x + hash(x) * 9, s - 18);
    for (let x = 0; x < W; x += .5) { const h = 3 + hash(x + 77) * 4; R(['#5d6b34', '#48592f', '#6f7d3c', '#3c4b29'][(hash(x + 9) * 4) | 0], x, s - h, .5, h + 8); }
    g = was; return k;
  }
  function tower(x, base, w, h, wall, dark) {
    R(wall, x, base - h, w, h); R(dark, x + w - 4, base - h, 4, h); g.globalAlpha = .25; R('#ffffff', x, base - h, 1, h); g.globalAlpha = 1; R(dark, x - 2, base - h - 2, w + 4, 3); R(wall, x - 2, base - h - 2.5, w + 4, .5);
    for (let r = 0; r < Math.floor(h / 5) - 1; r++) { g.globalAlpha = .35; R(dark, x, base - h + 2.5 + r * 5, w - 4, .5); g.globalAlpha = 1; for (let i = 0; i < Math.floor((w - 6) / 4); i++) { R(dark, x + 1.5 + i * 4, base - h + 4 + r * 5, 2.5, 3); g.globalAlpha = .3; R('#ffffff', x + 1.5 + i * 4, base - h + 4 + r * 5, .5, 3); g.globalAlpha = 1; } }
  }
  const wall = (y, side) => { // width of the rock on each side at world y
    const narrow = Math.max(4, Math.min(W * .16, 46));
    const m = y / PPM, k = Math.min(1, m / 1400);
    return Math.round(narrow * (.35 + k * .5) + (Math.sin(y * .045 + side * 2) * .22 + Math.sin(y * .013 + side) * .28) * narrow + hash(Math.floor(y / 5) + side * 50) * 4 + hash(Math.floor(y / 1.5) + side * 70) * 1.4);
  };
  // Rock is painted once in strips and then scrolled, which keeps the descent smooth on phones.
  const STRIP = 64, SW = 90;
  function strip(n) {
    let c = rock.get(n); if (c) return c; const was = g;
    c = [0, 1].map(side => { const k = document.createElement('canvas'); k.width = SW * FINE; k.height = STRIP * FINE; g = k.getContext('2d'); g.setTransform(FINE, 0, 0, FINE, 0, 0);
      for (let y = n ? 0 : 3; y < STRIP; y += .5) { const wy = n * STRIP + y, c = ramp(ROCK, wy / PPM), ledge = hash(Math.floor(wy / 6)), layer = hash(Math.floor(wy / 2.5) + 90), w = Math.min(SW, wall(wy, side)), at = (d, m) => side ? SW - d - m : d, e = w * (.3 + layer * .2);
        g.fillStyle = css(mix(c, [0, 0, 0], .12 + ledge * .2)); g.fillRect(at(0, w), y, w, .5); g.fillStyle = css(mix(c, [230, 220, 170], .07 + layer * .06)); g.fillRect(at(w - e, e), y, e, .5);
        g.fillStyle = css(mix(c, [230, 220, 170], .26)); g.fillRect(at(w - 1, 1), y, 1, .5); g.fillStyle = css(mix(c, [0, 0, 0], .38)); for (let q = 0; q < 3; q++) { const h = hash(wy * 3.7 + q * 41 + side * 13); if (h > .45) g.fillRect(at(Math.round(hash(wy * 1.9 + q * 17 + side) * w * 2) / 2, 1), y, h > .8 ? 1.5 : .5, .5); } }
      return k; });
    g = was; rock.set(n, c); if (rock.size > 24) rock.delete(rock.keys().next().value); return c;
  }
  function lit(x, y, n) { return hash(x * 7.3 + y * 3.1) > .6 ? n : null; }
  function landmarks(top) {
    const at = (m) => Math.round(m * PPM - top), vis = (y, h) => y > -20 && y - h < H + 20;
    const s = Math.max(.8, Math.min(1.5, W / 260)), L = f => Math.round(f * s);
    // SLC: glass front with lights still on
    let y = at(1000) + 60; if (vis(y, 60)) { const w = L(78); R('#2c4d4f', 0, y - 44, w, 44); R('#173436', 0, y - 47, w + 4, 4); for (let i = 0; i < w - 4; i += 7) for (let j = 0; j < 4; j++) { const on = lit(i, j, 1); R('#1b3a3c', i + 1.5, y - 40.5 + j * 10, 6, 8); R(on ? '#ffdf87' : '#4e8a88', i + 2, y - 40 + j * 10, 5, 7); R(on ? '#fff3c4' : '#7ab5ae', i + 2, y - 40 + j * 10, 5, 1); R(on ? '#b98c3c' : '#2f6664', i + 4, y - 40 + j * 10, .5, 7); R(on ? '#b98c3c' : '#2f6664', i + 2, y - 36.5 + j * 10, 5, .5); if (on && hash(i + j * 9) > .5) { R('#5a4522', i + 5, y - 35.5 + j * 10, 1.5, 2.5); R('#5a4522', i + 5.2, y - 36.5 + j * 10, 1, 1); } } R('#5f8f8a', 0, y - 47, w + 4, .5); R('#22393a', 0, y, w + 10, 5); sign('SLC', w - 22, y - 58, '#ffd23f'); }
    // MC: stacked concrete floors
    y = at(2500) + 74; if (vis(y, 90)) { const w = L(88); for (let j = 0; j < 6; j++) { R('#5d6a6c', W - w + j % 2 * 3, y - 78 + j * 13, w, 8); R('#8a9896', W - w + j % 2 * 3, y - 78 + j * 13, w, .5); R('#414e52', W - w + j % 2 * 3, y - 71.5 + j * 13, w, 1.5); for (let i = 0; i < w; i += 11) R('#4d5a5d', W - w + i + j % 2 * 3, y - 77 + j * 13, .5, 6); R('#1a2a33', W - w + 5, y - 70 + j * 13, w, 5); for (let i = 8; i < w; i += 9) if (lit(i, j + 9, 1)) { R('#ffcf6b', W - w + i, y - 70 + j * 13, 5, 3); R('#fff0b8', W - w + i, y - 70 + j * 13, 5, .5); R('#8f6a2a', W - w + i + 2.5, y - 70 + j * 13, .5, 3); } } R('#2b3a42', W - w - 8, y, w + 8, 6); sign('MC', W - w + 4, y - 92, '#ffd23f'); }
    // Dana Porter: sunken library tower
    y = at(4000) + 96; if (vis(y, 130)) { const w = L(64); tower(6, y, w, 104, '#48546a', '#1b2438'); for (let r = 0; r < 18; r++) for (let i = 0; i < (w - 6) / 4; i++) if (lit(i + 3, r + 20, 1) && hash(i * r + 4) > .6) R('#ffcf6b', 8 + i * 4, y - 100 + r * 5, 2, 3); R('#1c2436', 0, y, w + 20, 6); sign('DP', w - 8, y - 118, '#c39bff'); }
    // Tunnels: brick arches with pipes and lamps
    for (let k = 0; k < 4; k++) { y = at(6000 + k * 310) + 60; if (!vis(y, 70)) continue; for (const side of [0, 1]) { const w = L(50), x = side ? W - w : 0;
      R('#4a2c2c', x, y - 58, w, 62); for (let r = 0; r < 10; r++) for (let i = 0; i < w; i += 9) { const h = hash(i + r * 31 + side * 7); R(h > .7 ? '#74453c' : h > .3 ? '#623936' : '#54302f', x + i + (r % 2) * 4, y - 56 + r * 6, 8, 5); R('#865447', x + i + (r % 2) * 4, y - 56 + r * 6, 8, .5); if (h > .85) R('#3f5c3a', x + i + (r % 2) * 4 + 2, y - 53 + r * 6, 4, 2); }
      const ax = x + w / 2, aw = Math.round(w * .3); ellipse(ax, y - 28, aw, aw, (a, b, v) => R('#0c0910', a, b, v, .5)); R('#0c0910', ax - aw, y - 28, aw * 2, 32);
      R('#8a8f86', x, y - 52, w, 3); R('#c3c8bd', x, y - 51.5, w, .5); R('#5b605b', x, y - 49.5, w, 1); for (let i = 6; i < w; i += 14) R('#6d726b', x + i, y - 52.5, 2, 4.5); R('#ffb84a', ax - 2, y - 48, 5, 4); glow(ax, y - 45, 26, '#ffb84a', .4); } }
    // the bottom
    y = at(7000) + 26; if (y < H) { R('#2a1e24', 0, y, W, H - y); R('#4c3a34', 0, y, W, 2); for (let x = 0; x < W; x += .5) R(['#4c3a34', '#5d4840', '#3d2e2c'][(hash(x) * 3) | 0], x, y - hash(x + 4), .5, 2 + hash(x + 8) * 3); for (let x = 0; x < W; x += 6) { R('#ffd23f', x + hash(x) * 5, y - 1 + hash(x + 1) * 5, 1.5, 1); R('#fff3b0', x + hash(x) * 5, y - 1 + hash(x + 1) * 5, .5, .5); } }
  }
  const GLYPH = { S: ['###', '#..', '###', '..#', '###'], L: ['#..', '#..', '#..', '#..', '###'], C: ['###', '#..', '#..', '#..', '###'], M: ['#.#', '###', '###', '#.#', '#.#'], D: ['##.', '#.#', '#.#', '#.#', '##.'], P: ['###', '#.#', '###', '#..', '#..'] };
  function sign(s, x, y, c) { R('#0d1413', x - 3, y - 3, s.length * 8 + 4, 16); [...s].forEach((ch, n) => GLYPH[ch].forEach((r, j) => { for (let i = 0; i < 3; i++) if (r[i] === '#') R(c, x + n * 8 + i * 2, y + j * 2, 2, 2); })); }

  const FISH = [['common', 60, 1500], ['uncommon', 350, 2900], ['rare', 1300, 4500], ['deep', 3600, 6900]];
  function life(top) {
    for (const [f, [key, a, b]] of FISH.entries()) for (let i = 0; i < 24; i++) {
      const y = (a + (b - a) * (i + hash(i + f * 20)) / 24) * PPM - top; if (y < -14 || y > H + 4) continue;
      const w = Sprites.fish(key).width / FINE, sp = 4 + hash(i * 3 + f) * 9, left = hash(i * 5 + f) > .5, span = W + w * 2;
      const p = (hash(i * 9 + f) * span + (calm.matches ? 0 : t * sp)) % span;
      if (key === 'deep') { const fx = left ? span - p - w + 2.5 : p - 2.5; glow(fx, y + 4.5 + Math.sin(t * 1.5 + i) * 2, 16, '#8effe2', .5); }
      creature(key, (left ? span - p : p) - w, y + Math.sin(t * 1.5 + i) * 2, left);
    }
  }
  const POSES = 20, weed = new Map();
  function pose(v, side, f) {
    const id = v * 1000 + side * 100 + f; let k = weed.get(id); if (k) return k; const was = g; k = document.createElement('canvas'); k.width = 70 * FINE; k.height = 60 * FINE; g = k.getContext('2d'); g.setTransform(FINE, 0, 0, FINE, 0, 0);
    for (let q = 0; q < 3; q++) { const n = 16 + hash(v + q * 9) * 34, lean = (side ? -1 : 1) * (.05 + q * .09); for (let j = 0; j < n; j++) { const sx = 35 + (side ? -q * 3 : q * 3) + j * lean + Math.sin(f / POSES * Math.PI * 2 + j * .14 + q) * j * .045, sy = 58 - j; R(['#3f6b32', '#5b8c40', '#7da24a'][q], sx, sy, 1.5, 1); R('#a5c46a', sx, sy, .5, 1); if (j % 5 === q && j > 4) { const d = j % 10 < 5 ? 1 : -1; R('#6f9c46', sx + (d > 0 ? 1.5 : -2.5), sy - .5, 2.5, 1); R('#8fb85a', sx + (d > 0 ? 3 : -3), sy - 1.5, 1.5, 1); } } }
    g = was; weed.set(id, k); return k;
  }
  function weeds(top) {
    for (let i = 0; i < 52; i++) { const m = 90 + i * 37, y = m * PPM - top; if (y < -10 || y > H + 60) continue; const side = i % 2, x = side ? W - wall(m * PPM, 1) : wall(m * PPM, 0) - 2;
      put(pose(i % 6, side, calm.matches ? 0 : Math.floor(((t * 1.3 + i) / (Math.PI * 2) % 1) * POSES)), x - 35, y - 58); }
  }

  const F = (size, fam) => { o.font = `${size}px ${fam === 'mono' ? "'DM Mono',monospace" : "'Jersey 15',monospace"}`; };
  const TXT = (s, x, y, c, a = 1, al = 'left') => { o.globalAlpha = a; o.fillStyle = c; o.textAlign = al; o.lineWidth = 3; o.lineJoin = 'round'; o.strokeStyle = '#0b1a1ecc'; o.strokeText(s, x, y); o.fillText(s, x, y); o.globalAlpha = 1; };
  const NOTES = [ // side, metres, words. All from the university's History page, or the game's own zones
    [1, 120, 'the light begins to fade'], [0, 260, '1957: the university begins'], [1, 420, '1958: first building completed'], [0, 640, '1962: co-op expands to physics'], [1, 860, 'minnows thin out from here'],
    [0, 1000, 'SLC DROP-OFF', 1], [1, 1330, '1975: first arts co-op stream'], [0, 1720, 'perch territory'], [1, 2100, '2003: Tatham Centre opens'],
    [1, 2500, 'MC TRENCH', 1], [0, 2850, '2004: "death switch" gene discovered'], [1, 3250, '2006: pharmacy opens in Kitchener'], [0, 3650, 'the sunlight is gone'],
    [0, 4000, 'DANA PORTER ABYSS', 1], [1, 4400, '2018: Nobel Prize for Donna Strickland'], [0, 4850, '2019: first image of a black hole'], [1, 5400, 'anglerfish territory'],
    [0, 6000, 'THE CAMPUS TUNNELS', 1], [1, 6500, 'nobody has a map of this part'], [0, 6900, 'a perfect dive ends just below']];
  function overlay(top, sx, sy) {
    const X = innerWidth, Y = innerHeight, k = Y / H, py = m => (m * PPM - top) * PX;
    o.setTransform(dpr, 0, 0, dpr, 0, 0); o.clearRect(0, 0, X, Y); o.textBaseline = 'middle'; if (!ruler) return;
    const rx = X - 12; o.fillStyle = '#fbf6e6';
    const hidden = y => X < 760 && y > sy * PX - 150 && y < sy * PX + 125; // keep words off the submarine
    const m0 = Math.max(0, Math.ceil(top / PPM / 50) * 50);
    o.globalAlpha = .4; o.fillRect(rx, Math.max(0, py(0)), 2, Math.min(Y, py(7000)) - Math.max(0, py(0)));
    for (let m = m0; m <= 7000 && py(m) < Y; m += 50) { const big = m % 100 === 0; o.globalAlpha = big ? .6 : .35; o.fillRect(rx - (big ? 14 : 7), py(m), big ? 14 : 7, 2); if (big && !(Math.abs(m - depth) < 25)) { F(12, 'mono'); TXT((m ? '-' : '') + m.toLocaleString('en-CA') + 'm', rx - 18, py(m), '#fbf6e6', .7, 'right'); o.fillStyle = '#fbf6e6'; } }
    o.globalAlpha = 1;
    for (const [side, m, s, zone] of NOTES) { const y = py(m) - (zone ? 18 : 0); if (landed || y < 130 || y > Y - 90 || hidden(y)) continue; F(zone ? 20 : 12.5, zone ? '' : 'mono'); const c = Math.min(1, Math.min(y - 130, Y - 90 - y) / 60); if (side) TXT(s, X - 78, y, zone ? '#ffd23f' : '#fbf6e6', c * (zone ? .95 : .62), 'right'); else TXT(s, 18, y, zone ? '#ffd23f' : '#fbf6e6', c * (zone ? .95 : .62)); }
    for (const l of lines) { const y = py(l.m); if (landed || y < 110 || y > Y || hidden(y)) continue; F(18); TXT(`${l.n} · ${l.p}`, X - 82, y - 12, l.hit ? l.c : '#fbf6e6', l.hit ? 1 : .7, 'right'); }
    for (const l of trail) { const y = py(l.m); if (y < 0 || y > Y || (landed && l.m === landed.m)) continue; o.fillStyle = l.c; o.fillRect(rx - 20, y - 1, 22, 4); }
    { const y = py(depth); o.fillStyle = '#ffd23f'; o.beginPath(); o.moveTo(X - 26, y); o.lineTo(X - 12, y - 7); o.lineTo(X - 12, y + 7); o.fill(); F(16); TXT('YOU', X - 30, y, '#ffd23f', 1, 'right'); }
    if (tag) { const a = tag.fixed || calm.matches ? 0 : Math.sin(t * 5) * .13, cx = sx * PX, cy = sy * PX + 96; let fs = 26; F(fs); let s = tag.s; while (o.measureText(s).width > X - 110 && fs > 15) F(--fs); const w = o.measureText(s).width + 34; o.save(); o.translate(cx, cy); o.rotate(a); o.fillStyle = '#0d1413'; o.fillRect(-w / 2, -21, w, 42); o.fillRect(-w / 2 - 4, -16, w + 8, 32); o.strokeStyle = tag.c; o.lineWidth = 2; o.strokeRect(-w / 2, -21, w, 42); TXT(s, 0, 1, tag.c, 1, 'center'); o.restore(); }
    if (wash) { wash.a -= .016; if (wash.a <= 0) wash = null; else { o.globalAlpha = wash.a; o.fillStyle = wash.c; o.fillRect(0, 0, X, Y); o.globalAlpha = 1; } }
  }
  function frame(now) {
    requestAnimationFrame(frame);
    const dt = Math.min(.1, (now - last) / 1000 || 0); last = now; t += dt;
    const moving = moveT < 1; let ease = 1;
    if (moving) { moveT = Math.min(1, moveT + dt / moveD); const e = ease = flat ? .5 - Math.cos(Math.PI * moveT) / 2 : .5 - Math.cos(Math.PI * (1 - Math.pow(1 - moveT, 1.7))) / 2; depth = from + (to - from) * e; if (onMove) onMove(depth); for (const l of lines) if (!l.hit && depth >= l.m - .5 && l.m <= to) { l.hit = true; if (onLine) onLine(l); } if (moveT === 1) { depth = to; const f = onDone; onDone = null; if (f) f(); } }
    anchor += (aim - anchor) * Math.min(1, dt * (calm.matches ? 60 : 4)); shake = Math.max(0, shake - dt);
    const sway = calm.matches ? 0 : Math.sin(t * 1.6) * 1.6;
    // The camera follows the submarine down and never scrolls back up during a dive.
    const goal = depth * PPM - H * anchor + (depth < 60 ? 4 * (1 - depth / 60) : 0);
    if (cam === null || !ruler) cam = goal; else if (moving) cam = camFrom + (to * PPM - H * anchor - camFrom) * ease; else if (goal > cam || loose) cam += (goal - cam) * Math.min(1, dt * 5);
    const top = Math.round(cam * FINE) / FINE, sy = Math.round((depth * PPM - cam + (depth < 60 ? 4 * (1 - depth / 60) : 0)) * FINE) / FINE, surf = Math.round(-top);
    if (surf > 0) sky(surf);
    { const f = g.createLinearGradient(0, 0, 0, H); for (let k = 0; k <= 8; k++) f.addColorStop(k / 8, css(ramp(WATER, Math.max(0, H * k / 8 + top) / PPM))); g.fillStyle = f; g.fillRect(0, Math.max(0, surf), W, H); }
    // light shafts near the surface
    if (depth < 1500) { g.globalAlpha = .13 * (1 - depth / 1500); const lg = g.createLinearGradient(0, surf, 0, surf + 260); lg.addColorStop(0, '#ffeab0'); lg.addColorStop(1, '#ffeab000'); g.fillStyle = lg; for (let i = 0; i < 5; i++) { const x = W * (.1 + i * .2) + Math.sin(t * .3 + i) * 6; g.beginPath(); g.moveTo(x, surf); g.lineTo(x + 14, surf); g.lineTo(x - 30, surf + 260); g.lineTo(x - 74, surf + 260); g.fill(); } g.globalAlpha = 1; }
    for (let i = 0; i < 110; i++) { const y = ((hash(i) * 900 - top * .6 - t * 1.5) % (H + 10) + H + 10) % (H + 10); if (y > surf + 4) { g.globalAlpha = .3; R('#cfe8d8', hash(i + 40) * W, y, hash(i) > .7 ? 1 : .5, hash(i) > .7 ? 1 : .5); } } g.globalAlpha = 1;
    life(top);
    for (let n = Math.max(0, Math.floor(top / STRIP)); n * STRIP - top < H; n++) { const c = strip(n), y = n * STRIP - top; g.drawImage(c[0], 0, y, SW, STRIP); g.drawImage(c[1], W - SW, y, SW, STRIP); }
    weeds(top); landmarks(top);
    const x = Math.round(W / 2), y = Math.round((sy + sway) * FINE) / FINE; spot = [x * PX, (y - 14) * PX];
    if (depth > 1200) { const k = Math.min(1, (depth - 1200) / 2600); g.fillStyle = '#ffe9a0'; for (const [s, al] of [[1, .10], [.6, .10]]) { g.globalAlpha = al * k; g.beginPath(); g.moveTo(x + 35, y); g.lineTo(x + 155, y - 34 * s + 8); g.lineTo(x + 155, y + 40 * s + 8); g.lineTo(x + 35, y + 7); g.fill(); } g.globalAlpha = 1; }
    if (!calm.matches && Math.random() < dt * (moving ? 40 : 4)) bubbles.push({ x: x - 41 + Math.random() * 6, y: y + top, v: 12 + Math.random() * 16, s: 1 + (Math.random() * 3 | 0), o: Math.random() * 9 });
    bubbles = bubbles.filter(b => { b.y -= b.v * dt; const by = b.y - top; if (b.y < 2 || by < -8) return false; const bx = b.x + Math.sin(t * 3 + b.o) * 2; g.globalAlpha = .75; if (b.s < 2) R('#cfeee4', bx, by, 1, 1); else { const r = b.s * .8; for (let k = 0; k < 18; k++) R(k > 9 && k < 14 ? '#ffffff' : '#bfe6da', bx + Math.cos(k / 2.86) * r, by + Math.sin(k / 2.86) * r, .5, .5); R('#ffffff', bx - r * .4, by - r * .4, .5, .5); } g.globalAlpha = 1; return true; });
    for (const l of trail) { const ly = Math.round(l.m * PPM - top); if (ly < 0 || ly > H || (landed && l.m === landed.m)) continue; g.globalAlpha = .45; for (let i = 2; i < W - 26; i += 5) R(l.c, i, ly, 3, .5); g.globalAlpha = 1; }
    for (const l of lines) { if (landed && l.m !== landed.m) continue; const ly = Math.round(l.m * PPM - top); if (ly < 0 || ly > H) continue; g.globalAlpha = l.hit ? 1 : .4; for (let i = 2; i < W - 26; i += 5) R(l.hit ? l.c : '#fbf6e6', i, ly, 3, 1); g.globalAlpha = 1; }
    sub(x, y, moving);
    sparks = sparks.filter(p => { p.l -= dt; p.x += p.vx * dt; p.y += p.vy * dt; if (p.l <= 0) return false; R(p.l > .35 ? p.c : '#fff', x + p.x, y + p.y, 1.5, .5); R(p.l > .35 ? p.c : '#fff', x + p.x + .5, y + p.y - .5, .5, 1.5); return true; });
    overlay(top, x, y); cv.style.transform = ov.style.transform = shake && !calm.matches ? `translate(${(Math.random() - .5) * 14 * shake}px,${(Math.random() - .5) * 14 * shake}px)` : '';
    if (surf > -4 && surf < H) { // water line in front of the hull
      for (let i = 0; i < W; i += .5) { const w = calm.matches ? 0 : Math.sin(i * .09 + t * 1.8) * 1.2 + Math.sin(i * .21 - t * 1.1) * .6; R('#d8f2df', i, surf + 1.5 + w, .5, .5); R('#a9d8c4', i, surf + 2 + w, .5, 1); if (depth < 60) { g.globalAlpha = .6 * (1 - depth / 60); R('#3e8076', i, surf + 3 + w, .5, 22); g.globalAlpha = 1; } }
      for (let i = 0; i < 40; i++) { g.globalAlpha = .5; R('#cfeadb', hash(i + 200) * W, surf + 6 + hash(i + 300) * 30 + Math.sin(t + i) * .8, 3 + hash(i) * 7, .5); g.globalAlpha = 1; }
      for (let i = 0; i < 9; i++) R('#ffe3a0', W * .2 - 14 + hash(i) * 28 + Math.sin(t + i) * 3, surf + 8 + i * 5, 8 - i * .6, 1);
    }
  }
  requestAnimationFrame(frame);
  return {
    portrait, view: () => ({ cam, depth, sub: spot[1] / innerHeight }),
    dress: h => { hat = h; }, low: v => { calm.low = v; }, ruler: v => { ruler = v; },
    hatPicture: (c, h) => { c.width = 88; c.height = 92; c.getContext('2d').drawImage(Sprites.portrait(h), 0, 0); },
    setAnchor: (a, now) => { aim = a; if (now) anchor = a; },
    reset: () => { cam = null; loose = true; trail = []; depth = from = to = 0; moveT = 1; onDone = null; lines = []; tag = landed = null; },
    clear: () => { lines = []; tag = null; landed = null; },
    goto: (m, marks) => { depth = from = to = m; moveT = 1; cam = null; trail = marks || []; }, // picks up a saved dive
    drop: ({ m, tiers, label, color, seconds, move, line, done }) => { from = depth; to = m; camFrom = cam; loose = false; flat = seconds === 3.4; lines = tiers; tag = { s: label, c: color }; landed = null; moveT = 0; moveD = calm.matches ? .5 : seconds; onMove = move; onLine = line; onDone = () => { tag = null; landed = { m }; trail.push({ m, c: color }); done(); }; },
    rest: () => { loose = true; landed = { m: depth }; },
    slam: (c, n) => { shake = Math.min(1, .25 + n / 90); wash = calm.matches ? null : { c, a: .32 }; },
    honk: () => { honkUntil = t + .7; },
    near: (x, y) => Math.hypot(x - spot[0], y - spot[1]) < 95,
    cheer: (color, n) => { happyUntil = t + 1.6; if (!calm.matches) for (let i = 0; i < n; i++) { const a = Math.random() * 6.3, v = 25 + Math.random() * 55; sparks.push({ x: 0, y: -8, vx: Math.cos(a) * v, vy: Math.sin(a) * v, l: .5 + Math.random() * .7, c: color }); } },
  };
})();
