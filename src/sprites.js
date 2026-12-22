// Fine pixel sprites, shaded in code. One sprite pixel is half a scene unit (1.5 screen pixels).
const Sprites = (() => {
  const BAYER = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
  const cache = new Map();
  // Picks a colour from dark to light. The dither pattern gives soft steps without blurring any pixel.
  const shade = (ramp, v, x, y) => { const f = Math.max(0, Math.min(.999, v)) * (ramp.length - 1) + (BAYER[(x & 3) + (y & 3) * 4] / 16 - .47) * .8; return ramp[Math.max(0, Math.min(ramp.length - 1, Math.round(f)))]; };
  class Grid {
    constructor(w, h) { this.w = w; this.h = h; this.c = new Array(w * h).fill(null); }
    px(x, y, c) { x = Math.round(x); y = Math.round(y); if (c && x >= 0 && y >= 0 && x < this.w && y < this.h) this.c[y * this.w + x] = c; }
    at(x, y) { return x >= 0 && y >= 0 && x < this.w && y < this.h ? this.c[y * this.w + x] : null; }
    rect(x, y, w, h, c) { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) this.px(x + i, y + j, typeof c === 'function' ? c(x + i, y + j) : c); }
    disc(cx, cy, rx, ry, c) { for (let y = Math.ceil(cy - ry); y <= cy + ry; y++) for (let x = Math.ceil(cx - rx); x <= cx + rx; x++) { const nx = (x - cx) / rx, ny = (y - cy) / ry; if (nx * nx + ny * ny < 1) this.px(x, y, typeof c === 'function' ? c(x, y, nx, ny) : c); } }
    ball(cx, cy, rx, ry, ramp, bias = 0) { this.disc(cx, cy, rx, ry, (x, y, nx, ny) => shade(ramp, .62 + bias - ny * .5 - nx * .18 - (nx * nx + ny * ny) * .2, x, y)); }
    tube(pts, r0, r1, ramp) { // a smooth, shaded limb along a curve
      const P = curve(pts, 60); P.forEach(([x, y], i) => { const r = r0 + (r1 - r0) * i / (P.length - 1); this.disc(x, y, r, r, (a, b, nx, ny) => shade(ramp, .55 - ny * .3 - nx * .35, a, b)); }); }
    poly(pts, c) { const ys = pts.map(p => p[1]); for (let y = Math.floor(Math.min(...ys)); y <= Math.max(...ys); y++) { const xs = []; pts.forEach(([x0, y0], i) => { const [x1, y1] = pts[(i + 1) % pts.length]; if ((y0 <= y) !== (y1 <= y)) xs.push(x0 + (y - y0) / (y1 - y0) * (x1 - x0)); }); xs.sort((a, b) => a - b); for (let i = 0; i + 1 < xs.length; i += 2) for (let x = Math.ceil(xs[i]); x <= xs[i + 1]; x++) this.px(x, y, typeof c === 'function' ? c(x, y) : c); } }
    line(x0, y0, x1, y1, c) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1); for (let i = 0; i <= n; i++) this.px(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, c); }
    outline(c) { const add = []; for (let y = 0; y < this.h; y++) for (let x = 0; x < this.w; x++) if (!this.at(x, y) && (this.at(x - 1, y) || this.at(x + 1, y) || this.at(x, y - 1) || this.at(x, y + 1))) add.push([x, y]); add.forEach(([x, y]) => this.px(x, y, c)); return this; }
    canvas() { const k = document.createElement('canvas'); k.width = this.w; k.height = this.h; const g = k.getContext('2d'); for (let y = 0; y < this.h; y++) for (let x = 0; x < this.w; x++) { const c = this.at(x, y); if (c) { g.fillStyle = c; g.fillRect(x, y, 1, 1); } } return k; }
  }
  function curve(p, n) { const out = [], q = [p[0], ...p, p[p.length - 1]]; for (let s = 1; s < q.length - 2; s++) for (let i = 0; i < n / (p.length - 1); i++) { const t = i * (p.length - 1) / n, [a, b, c, d] = [q[s - 1], q[s], q[s + 1], q[s + 2]]; out.push([0, 1].map(k => .5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t * t * t))); } out.push(p[p.length - 1]); return out; }

  // ---- fish. All face right.
  function body(G, x0, x1, cy, up, dn, ramp, extra) { // up(t), dn(t): half heights from tail (0) to nose (1)
    for (let x = x0; x <= x1; x++) { const t = (x - x0) / (x1 - x0), a = up(t), b = dn(t); for (let y = Math.round(cy - a); y <= Math.round(cy + b); y++) { const v = y < cy ? (y - cy) / (a || 1) : (y - cy) / (b || 1), base = shade(ramp, .5 + v * .52 - (v > .72 ? .22 : 0), x, y); G.px(x, y, (extra && extra(x, y, t, v)) || base); } }
  }
  const arch = (p, q, h) => t => h * Math.pow(Math.sin(Math.PI * Math.pow(Math.min(1, Math.max(0, t)), p)), q);
  const rays = (a, b) => (x, y) => (x + y) % 3 ? a : b;
  const eye = (G, x, y, r, iris) => { G.disc(x, y, r, r, iris); G.disc(x + .3, y, r * .55, r * .55, '#0c0a0c'); G.px(x - 1, y - 1, '#ffffff'); };
  const FISH = {
    common: () => { const G = new Grid(38, 16); G.poly([[8, 8], [0, 2], [3, 8], [0, 14]], rays('#8f9c94', '#6d7a74')); G.poly([[17, 4], [15, 0], [24, 4]], rays('#9aa79c', '#7c8a80')); G.poly([[20, 11], [17, 15], [25, 11]], rays('#9aa79c', '#7c8a80'));
      body(G, 6, 35, 8, arch(.75, .62, 4.6), arch(.75, .62, 4.4), ['#4d5f5c', '#6f827b', '#9db0a4', '#cdd8c6', '#f4f6e4', '#ffffff'], (x, y, t, v) => Math.abs(v + .08) < .14 && t < .8 ? '#3f5557' : t > .73 && t < .77 && Math.abs(v) < .7 ? '#7f9086' : (x * 2 + y) % 5 === 0 && v > .1 && v < .6 && t < .72 ? '#e2ead8' : null); eye(G, 31, 7, 2, '#e9e2ac'); return G.outline('#26383a'); },
    clever: () => { const G = new Grid(38, 30); G.poly([[7, 15], [0, 6], [2, 15], [0, 24]], rays('#d8792a', '#a9561a')); G.poly([[11, 7], [14, 0], [27, 1], [28, 7]], rays('#c86a20', '#934612')); G.poly([[13, 23], [15, 29], [25, 28], [26, 22]], rays('#c86a20', '#934612'));
      body(G, 6, 35, 15, arch(.8, .5, 10.5), arch(.8, .5, 10.5), ['#8a4312', '#b8601c', '#e2832e', '#ffa94d', '#ffc77d', '#ffe6b8'], (x, y, t, v) => t < .68 && Math.floor(x + Math.sin(y * .5) * 1.4) % 6 < 2 && v < .75 ? shade(['#7c3a10', '#a9541a', '#cf7428'], .5 + v * .4, x, y) : t > .7 && t < .735 && Math.abs(v) < .75 ? '#a9541a' : null); G.disc(21, 17, 4, 3, rays('#ffc77d', '#d8792a'));
      G.rect(19, 10, 18, 1, '#1b1719'); G.rect(23, 11, 7, 5, (x, y) => x - y > 14 && x - y < 17 ? '#7d8fb0' : '#1b1719'); G.rect(31, 11, 6, 5, (x, y) => x - y > 21 && x - y < 24 ? '#7d8fb0' : '#1b1719'); G.line(32, 20, 34, 19, '#6e330c'); return G.outline('#3b1c0b'); },
    uncommon: () => { const G = new Grid(46, 26); G.poly([[8, 14], [0, 6], [3, 14], [0, 22]], rays('#ef8a3a', '#b85c1e')); G.poly([[17, 8], [19, 0], [22, 3], [25, 1], [28, 4], [31, 3], [34, 8]], rays('#5c8f45', '#2f5a30')); G.poly([[11, 9], [12, 4], [17, 8]], rays('#7fae58', '#3f6d38')); G.poly([[24, 20], [21, 25], [29, 20]], rays('#ef8a3a', '#b85c1e')); G.poly([[13, 18], [11, 23], [18, 19]], rays('#ef8a3a', '#b85c1e'));
      body(G, 7, 43, 13, arch(.82, .62, 7), arch(.82, .6, 7.4), ['#244a2c', '#3a6b38', '#5f9a4a', '#9fc45e', '#e6dc7e', '#fbf3c0'], (x, y, t, v) => t < .74 && (x + (y > 13 ? 1 : 0)) % 7 < 3 && v < .55 - ((x / 7 | 0) % 2) * .22 ? shade(['#17351f', '#234b2a', '#356338'], .6 + v * .5, x, y) : t > .74 && t < .77 && Math.abs(v) < .75 ? '#4f7f3c' : null); G.poly([[27, 14], [22, 17], [27, 18]], rays('#f4a254', '#d9762a')); eye(G, 38, 11, 2, '#ffd86a'); G.line(41, 15, 43, 14, '#2f4a24'); return G.outline('#122a18'); },
    rare: () => { const G = new Grid(60, 20); G.poly([[7, 10], [0, 2], [3, 10], [0, 18]], rays('#dd6a48', '#a03c28')); G.poly([[9, 6], [10, 0], [18, 2], [20, 6]], rays('#dd6a48', '#a03c28')); G.poly([[10, 14], [12, 19], [19, 14]], rays('#dd6a48', '#a03c28')); G.poly([[26, 14], [24, 18], [31, 15]], rays('#dd6a48', '#a03c28')); G.poly([[38, 14], [36, 18], [43, 14]], rays('#dd6a48', '#a03c28'));
      const top = t => t < .74 ? 5.2 * Math.pow(Math.sin(Math.PI * Math.min(.5, t * .8 + .1)), .7) : 5 - (t - .74) * 14.5, low = t => t < .74 ? 5 * Math.pow(Math.sin(Math.PI * Math.min(.5, t * .8 + .1)), .7) : 4.8 - (t - .74) * 12;
      body(G, 6, 57, 10, top, low, ['#22392a', '#38583a', '#557a48', '#7f9f5c', '#cfd592', '#f7f3cf'], (x, y, t, v) => t < .74 && v < .5 && ((x * 7 + y * 13 + (x * y) % 5) % 11 < 2) ? '#dbe4a0' : t > .73 && t < .75 ? '#38583a' : null); G.line(48, 11, 57, 10, '#1b2c20'); for (let x = 50; x < 57; x += 2) G.px(x, 11, '#fffdf0'); eye(G, 46, 7, 2, '#ffcf4a'); return G.outline('#101f16'); },
    deep: () => { const G = new Grid(48, 38); G.poly([[8, 24], [0, 16], [3, 24], [0, 33]], rays('#6b4a92', '#442c69')); G.poly([[13, 15], [15, 9], [25, 13]], rays('#6b4a92', '#442c69')); G.poly([[17, 33], [15, 37], [25, 35]], rays('#6b4a92', '#442c69'));
      body(G, 7, 42, 24, arch(1.05, .5, 11), arch(1.05, .5, 11.5), ['#22123c', '#35205a', '#4c3379', '#664a97', '#8468b4', '#a88fd2'].reverse(), (x, y, t, v) => (x * 5 + y * 11) % 23 === 0 && t < .6 ? '#b9a2e0' : null);
      G.poly([[27, 27], [35, 23], [44, 22], [42, 32], [33, 33]], '#0d0618'); for (let i = 0; i < 6; i++) { G.poly([[29 + i * 2.6, 26 - i * .8], [30 + i * 2.6, 30 - i * .6], [31 + i * 2.6, 26 - i * .8]], '#fbf7e6'); G.poly([[31 + i * 2, 33], [32 + i * 2, 29], [33 + i * 2, 33]], '#e6dfc9'); }
      G.tube([[27, 13], [30, 5], [37, 3], [42, 7]], .8, .6, ['#4c3379', '#8468b4', '#a88fd2']); G.disc(43, 9, 3.2, 3.2, (x, y, nx, ny) => nx * nx + ny * ny < .35 ? '#ffffff' : '#8effe2'); eye(G, 31, 19, 2.6, '#d9ff8a'); return G.outline('#12082a'); },
    krillion: () => { const G = new Grid(52, 36), P = curve([[6, 27], [7, 17], [15, 10], [26, 11], [34, 16]], 60), gold = ['#8a4f10', '#c07c1a', '#eaa92a', '#ffd23f', '#ffe98a', '#fffbd6'];
      G.poly([[7, 25], [0, 27], [1, 33], [6, 30], [10, 34], [11, 27]], rays('#ff9a3c', '#c9631c')); for (let i = 0; i < 6; i++) { const x = 13 + i * 4; G.line(x, 17, x - 2, 26, '#ff9a3c'); G.line(x + 1, 17, x - 1, 26, '#c9631c'); }
      P.forEach(([x, y], i) => { const r = 3.4 + Math.sin(i / P.length * Math.PI) * 2.6 + i / P.length * 1.4; G.disc(x, y, r, r, (a, b, nx, ny) => i % 9 === 0 ? '#a8640f' : shade(gold, .55 - ny * .45, a, b)); });
      G.tube([[34, 16], [37, 10], [40, 7]], 3.4, 3, ['#070708', '#1a191d', '#34323a']); G.ball(41, 7, 5, 4.4, ['#070708', '#1a191d', '#34323a', '#4a4852']); G.poly([[37, 7], [39, 12], [43, 10], [41, 7]], '#fbf7e9'); G.poly([[45, 5], [51, 8], [45, 9]], '#e08a34'); G.line(45, 8, 50, 8, '#96531a'); G.px(43, 5, '#fff'); G.px(42, 5, '#fff'); G.px(43, 6, '#fff'); G.line(39, 3, 31, 0, '#ff9a3c'); return G.outline('#3a1d06'); },
  };
  const fish = key => { if (!cache.has(key)) cache.set(key, FISH[key]().canvas()); return cache.get(key); };

  // ---- hats: (x, y) is the crown of the head
  const HATS = {
    captain: (G, x, y) => { G.poly([[x - 13, y - 3], [x - 15, y - 9], [x - 8, y - 13], [x + 9, y - 13], [x + 14, y - 8], [x + 12, y - 3]], (a, b) => shade(['#b9b3a2', '#dcd6c4', '#f6f2e4', '#ffffff'], .9 - (b - y + 13) * .07, a, b)); G.rect(x - 12, y - 4, 25, 4, (a, b) => b === y - 4 ? '#3f6699' : '#1f3a63'); G.poly([[x + 4, y], [x + 18, y + 2], [x + 14, y + 3], [x + 3, y + 1]], '#141c2b'); G.rect(x + 1, y - 9, 5, 5, '#c98f1c'); G.rect(x + 2, y - 8, 3, 3, '#ffe27a'); },
    toque: (G, x, y) => { G.disc(x, y - 3, 12, 10, (a, b) => shade((a - x + 40) % 4 < 2 ? ['#b98a10', '#e6b32a', '#ffd23f'] : ['#d6a41e', '#ffd23f', '#ffeb9a'], .8 - (b - y + 13) * .05, a, b)); G.rect(x - 12, y - 6, 25, 2, '#1d1a17'); G.rect(x - 13, y - 2, 27, 5, (a, b) => (a & 3) < 2 ? '#fbf6e6' : '#d7cfb8'); G.ball(x, y - 15, 4, 4, ['#b8b09a', '#ded7c4', '#fffbef']); },
    hardhat: (G, x, y) => { G.disc(x, y - 1, 13, 12, (a, b, nx, ny) => ny > .1 ? null : shade(['#a8a89f', '#d0d0c8', '#eeeee8', '#ffffff'], .7 - ny * .3 - nx * .3, a, b)); G.rect(x - 2, y - 14, 5, 14, '#d2d2c8'); G.rect(x - 1, y - 14, 1, 14, '#ffffff'); G.rect(x - 14, y - 1, 33, 3, (a, b) => b === y - 1 ? '#ffffff' : '#c2c2b8'); },
    grad: (G, x, y) => { G.rect(x - 9, y - 6, 19, 8, (a, b) => shade(['#17171f', '#24242f', '#33333f'], .7 - (a - x) * .03, a, b)); G.poly([[x - 18, y - 9], [x, y - 14], [x + 19, y - 9], [x, y - 4]], '#3a3a49'); G.line(x - 18, y - 9, x, y - 4, '#1c1c26'); G.line(x, y - 4, x + 19, y - 9, '#1c1c26'); G.line(x, y - 9, x - 15, y - 7, '#ffd23f'); G.rect(x - 16, y - 7, 1, 9, '#ffd23f'); G.rect(x - 17, y + 1, 3, 5, '#e0a51c'); },
  };

  // ---- the goose: (x, y) is the base of the neck
  function goose(G, x, y, { hat, honk, happy, blink }) {
    const down = ['#2f2118', '#4a3526', '#6a4e39', '#8b6b50', '#a98a6b'], black = ['#050506', '#121215', '#232228', '#3a3841'], white = ['#cfc6b0', '#efe8d6', '#fffdf4'];
    G.poly([[x - 36, y - 12], [x - 27, y - 19], [x - 20, y - 6], [x - 28, y - 2]], (a, b) => (a + b) % 5 < 2 ? '#1c1613' : '#33261d'); G.poly([[x - 32, y - 4], [x - 22, y - 6], [x - 20, y + 3], [x - 27, y + 3]], '#f2ecdc');       // tail
    G.ball(x - 9, y - 4, 24, 16, down, -.06);                                                                                                                          // body
    G.disc(x + 7, y - 2, 11, 14, (a, b, nx, ny) => nx < -.45 ? null : shade(['#8f7556', '#b89b77', '#dcc7a2', '#f1e3c6'], .55 + nx * .3 - ny * .15, a, b));              // chest
    for (let r = 0; r < 4; r++) for (let i = 0; i < 5 - (r > 2 ? 1 : 0); i++) { const fx = x - 27 + i * 6 + r * 2, fy = y - 14 + r * 5; G.disc(fx + 3, fy + 2, 4, 3.4, (a, b, nx, ny) => ny > .35 || nx < -.75 ? '#b2937180'.slice(0, 7) : shade(down, .5 - ny * .25 - r * .06, a, b)); } // wing feathers
    G.poly([[x - 30, y - 1], [x - 12, y + 3], [x - 8, y + 7], [x - 24, y + 5]], '#2a1d15');                                                                             // wing tip
    G.tube([[x + 3, y - 5], [x + 6, y - 18], [x + 2, y - 32], [x + 7, y - 46]], 7.4, 5.4, black);                                                                       // neck
    G.disc(x + 11, y - 49, 11.5, 9, (a, b, nx, ny) => shade(black, .45 - ny * .45 - nx * .1, a, b));                                                                     // head
    G.poly([[x + 1, y - 50], [x + 6, y - 53], [x + 10, y - 46], [x + 15, y - 42], [x + 10, y - 39], [x + 4, y - 42]], (a, b) => shade(white, .85 - (b - y + 53) * .05, a, b)); // chinstrap
    const ex = x + 14, ey = y - 52;
    if (happy) { G.line(ex - 3, ey + 1, ex, ey - 2, '#fffdf4'); G.line(ex, ey - 2, ex + 3, ey + 1, '#fffdf4'); } else if (blink) G.rect(ex - 2, ey, 5, 1, '#6a6772');
    else { G.disc(ex, ey, 3, 3, '#fffdf4'); G.disc(ex + 1, ey, 1.8, 1.8, '#0b0a0c'); G.px(ex, ey - 1, '#ffffff'); }
    const bill = ['#1c1a1d', '#35323a', '#524e59', '#77727f'], bx = x + 21, by = y - 49;
    if (honk) { G.poly([[bx, by - 5], [bx + 8, by - 6], [bx + 14, by - 3], [bx + 1, by - 1]], (a, b) => shade(bill, .8 - (b - by + 6) * .15, a, b)); G.poly([[bx, by - 1], [bx + 9, by - 2], [bx + 8, by + 5], [bx, by + 5]], '#7c1f22'); G.poly([[bx + 1, by + 2], [bx + 8, by + 1], [bx + 7, by + 4], [bx + 1, by + 4]], '#ef7d7a'); G.poly([[bx, by + 5], [bx + 10, by + 5], [bx + 7, by + 8], [bx, by + 8]], '#35323a'); }
    else { G.poly([[bx - 1, by - 4], [bx + 6, by - 4], [bx + 14, by + 1], [bx + 13, by + 3], [bx, by + 4]], (a, b) => shade(bill, .8 - (b - by + 4) * .11, a, b)); G.line(bx, by + 1, bx + 13, by + 2, '#0c0b0d'); G.px(bx + 5, by - 2, '#0c0b0d'); G.px(bx + 6, by - 2, '#0c0b0d'); }
    HATS[hat](G, x + 9, y - (hat === 'toque' ? 60 : 57));
  }

  // ---- the submarine. Origin (100, 118) in a 200 x 176 grid.
  const OX = 100, OY = 118, GOLD = ['#5e3a0a', '#8d5c12', '#b97e1a', '#dda023', '#f7c230', '#ffdc66', '#fff2b4'];
  function sub(o) {
    const id = JSON.stringify(o); if (cache.has(id)) return cache.get(id);
    if (cache.size > 90) cache.clear();
    const G = new Grid(200, 176), X = OX, Y = OY, dx = X + 6, dy = Y - 42, steel = ['#1e2a2c', '#3a4a4b', '#637574', '#98aaa5', '#d5e2da'];
    G.rect(X - 82, Y - 2, 14, 7, (a, b) => shade(steel, .8 - (b - Y + 2) * .12, a, b)); const w = [17, 11, 3, 11][o.prop]; for (const s of [-1, 1]) G.disc(X - 82, Y + 1 + s * w * .52, 2.6, Math.max(1.5, w * .5), (a, b, nx) => nx < 0 ? '#f3ead0' : '#b8a988'); G.ball(X - 83, Y + 1, 4, 4, steel); // propeller
    G.poly([[X - 74, Y - 23], [X - 58, Y - 20], [X - 48, Y - 4], [X - 48, Y + 18], [X - 58, Y + 26], [X - 74, Y + 28], [X - 68, Y + 2]], (a, b) => shade(GOLD, .72 - (b - Y + 23) * .013 - ((a - X) % 9 === 0 ? .25 : 0), a, b)); // tail fins
    G.disc(dx, dy, 48, 48, '#0e2529'); G.disc(dx, dy, 45.5, 45.5, (a, b, nx, ny) => shade(o.dark ? ['#0e2a30', '#17393d', '#22504f', '#2f6a64', '#4a8d80'] : ['#2d6a68', '#4d918a', '#79b8ab', '#a3d5c4', '#cdeedd'], .55 - ny * .42 - nx * .12, a, b)); // glass
    if (o.dark) G.disc(dx + 2, dy + 4, 30, 32, (a, b, nx, ny) => { const r = nx * nx + ny * ny; return r > .75 ? null : shade(['#2f6a64', '#5f9a80', '#b7b877', '#ffe08a'], .95 - r * 1.1, a, b); }); // cabin light
    for (let i = 0; i < 3; i++) G.rect(dx - 36 + i * 9, dy + 16, 7, 20, (a, b) => b === dy + 16 ? '#8fb3a8' : '#24474a'); // seat back
    G.poly([[dx + 22, dy + 34], [dx + 24, dy + 14], [dx + 38, dy + 16], [dx + 38, dy + 34]], '#1c3134'); [[27, 18, '#ff6b4a'], [31, 18, '#ffd23f'], [27, 23, '#7fd6a0'], [31, 23, '#8fd0ff']].forEach(([a, b, c]) => G.rect(dx + a, dy + b, 3, 3, c)); // controls
    goose(G, dx - 8, dy + 30, o);
    G.disc(X, Y + 8, 68, 28, '#241a0c'); // hull outline, then the shaded shell
    G.disc(X, Y + 8, 66, 26, (a, b, nx, ny) => { const seam = Math.abs(ny - .28) < .055, band = ny > .34; if (seam) return '#3a2710'; return shade(GOLD, (band ? .42 : .66) - ny * .44 - nx * .06 - (Math.abs(nx + .62) < .012 || Math.abs(nx - .52) < .012 ? .3 : 0) + (ny < -.55 && ny > -.78 && nx < .5 && nx > -.6 ? .28 : 0), a, b); });
    for (let i = -7; i <= 7; i++) { const a = X + i * 8, h = 26 * Math.sqrt(Math.max(0, 1 - (i * 8 / 66) ** 2)); if (h > 17) { G.px(a, Y + 12, '#fff2b4'); G.px(a, Y + 13, '#8d5c12'); } }
    G.rect(X - 42, Y - 20, 96, 8, (a, b) => b === Y - 20 || b === Y - 13 || a === X - 42 || a === X + 53 ? '#241a0c' : shade(['#8c7a4c', '#c9b67c', '#f3e4b0', '#fffbe0'], .85 - (b - Y + 20) * .13, a, b)); for (let i = 0; i < 9; i++) G.rect(X - 36 + i * 11, Y - 17, 2, 2, '#7a6636'); // collar
    for (const p of [-37, -12, 13]) { const cx = X + p, cy = Y + 1; G.disc(cx, cy, 9, 9, '#241a0c'); G.disc(cx, cy, 8, 8, (a, b, nx, ny) => shade(['#7a6636', '#c9b67c', '#fff6cf'], .5 - ny * .5, a, b)); G.disc(cx, cy, 5.6, 5.6, (a, b, nx, ny) => shade(['#14363b', '#2f6e6d', '#7cc4b8', '#d8fff2'], .5 - ny * .45 - nx * .3, a, b)); G.rect(cx - 3, cy - 3, 3, 2, '#ffffff'); }
    G.disc(X + 61, Y + 5, 10, 11, '#241a0c'); G.disc(X + 61, Y + 5, 8.5, 9.5, (a, b, nx, ny) => shade(steel, .5 - ny * .4, a, b)); G.disc(X + 64, Y + 5, 5.5, 7.5, (a, b, nx, ny) => shade(['#ffcf6b', '#ffe9a0', '#fffbe0', '#ffffff'], .8 - (nx * nx + ny * ny) * .7, a, b)); // headlight
    G.rect(X - 51, Y - 42, 6, 26, (a, b) => a === X - 51 || a === X - 46 ? '#241a0c' : shade(steel, .9 - (a - X + 51) * .16, a, b)); G.rect(X - 61, Y - 47, 17, 8, (a, b) => b === Y - 47 || b === Y - 40 || a === X - 45 ? '#241a0c' : shade(steel, .85 - (b - Y + 47) * .1, a, b)); G.rect(X - 61, Y - 46, 2, 6, '#bdf5e6'); // periscope
    for (let k = 0; k < 2; k++) for (let i = 0; i < 90; i++) { const t = 3.45 + i / 90 * (k ? .5 : 1), r = k ? 35 : 40.5; for (let j = 0; j < (k ? 1 : 2.4); j++) G.px(dx + Math.cos(t) * (r - j), dy + Math.sin(t) * (r - j), k ? '#dffcf0' : '#ffffff'); } // reflections
    for (let i = 0; i < 26; i++) { const t = .15 + i / 26 * .5; G.px(dx + Math.cos(t) * 42, dy + Math.sin(t) * 42, '#e9fff6'); }
    const c = G.canvas(); cache.set(id, c); return c;
  }
  function portraitOf(hat) { const G = new Grid(88, 92); G.disc(44, 46, 64, 64, (x, y) => shade(['#3d8078', '#5fa398', '#8cc4ba', '#b8e0d2'], 1 - y / 92, x, y)); goose(G, 40, 84, { hat }); return G.canvas(); }

  // ---- scenery pieces
  function cloud(n) { const w = 90 + n * 22, G = new Grid(w, 34), ramp = ['#c88276', '#e6a487', '#f7c79c', '#ffe3bb', '#fff5dc']; for (let i = 0; i < 9; i++) { const k = i / 8, r = 5 + Math.sin(k * Math.PI) * 9 + ((i * 7 + n * 3) % 5); G.disc(r + 2 + k * (w - r * 2 - 4), 26 - r * .4, r * 1.25, r * .8, (x, y) => y > 28 ? null : shade(ramp, 1 - (y - 6) / 26, x, y)); } G.rect(8, 27, w - 16, 2, (x, y) => shade(ramp, .15, x, y)); return G.canvas(); }
  function tree(n) { const S = [['#4c1e14', '#7d331c', '#a94c22', '#d0702e', '#eb9c4c'], ['#4f2f0c', '#84541a', '#b98022', '#dda838', '#f5cf6a'], ['#26301a', '#3e4d25', '#5c6d32', '#829343', '#aeb862'], ['#401a1c', '#6e2a2a', '#96403a', '#bb5e4c', '#d98a6a']][n % 4], G = new Grid(34, 44); G.rect(16, 28, 3, 16, '#3a281e'); [[17, 14, 13, 13], [9, 21, 8, 8], [25, 21, 8, 8], [17, 25, 11, 7]].forEach(([x, y, a, b]) => G.disc(x, y, a, b, (p, q, nx, ny) => nx * nx + ny * ny > .8 && (p * 7 + q * 5 + n) % 3 === 0 ? null : shade(S, .62 - ny * .3 - nx * .25 - ((p * 3 + q * 7 + n) % 7 === 0 ? .22 : 0), p, q))); return G.canvas(); }
  const memo = (k, f) => { if (!cache2.has(k)) cache2.set(k, f()); return cache2.get(k); }, cache2 = new Map();
  return { fish, sub, OX, OY, portrait: portraitOf, cloud: n => memo('c' + n, () => cloud(n)), tree: n => memo('t' + n, () => tree(n)), shade };
})();
