// All sound is generated in the browser, so there are no audio files to license.
const Sound = (() => {
  let ac, out, bed, muted = false;
  try { muted = localStorage.getItem('uwk-muted') === '1'; } catch {}
  function start() {
    if (ac) { ac.resume(); return; }
    const C = window.AudioContext || window.webkitAudioContext; if (!C) return;
    ac = new C(); out = ac.createGain(); out.gain.value = muted ? 0 : .55; out.connect(ac.destination);
    const len = ac.sampleRate * 3, b = ac.createBuffer(1, len, ac.sampleRate), d = b.getChannelData(0); let v = 0;
    for (let i = 0; i < len; i++) { v = (v + (Math.random() * 2 - 1) * .02) / 1.02; d[i] = v * 3.5; }
    const fade = ac.sampleRate * .2; for (let i = 0; i < fade; i++) { const k = i / fade; d[i] = d[i] * k + d[len - fade + i] * (1 - k); }
    const s = ac.createBufferSource(), f = ac.createBiquadFilter(); bed = ac.createGain();
    s.buffer = b; s.loop = true; s.loopEnd = 2.8; f.type = 'lowpass'; f.frequency.value = 320; bed.gain.value = .22; s.connect(f).connect(bed).connect(out); s.start();
  }
  function tone(type, f0, f1, at, dur, vol, filter) {
    if (!ac) return; const T = ac.currentTime + at, o = ac.createOscillator(), a = ac.createGain();
    o.type = type; o.frequency.setValueAtTime(f0, T); o.frequency.exponentialRampToValueAtTime(f1, T + dur);
    a.gain.setValueAtTime(.0001, T); a.gain.exponentialRampToValueAtTime(vol, T + .012); a.gain.exponentialRampToValueAtTime(.0001, T + dur);
    let n = o; if (filter) { const q = ac.createBiquadFilter(); q.type = 'bandpass'; q.frequency.value = filter; q.Q.value = 1.6; n = o.connect(q); } n.connect(a).connect(out); o.start(T); o.stop(T + dur + .05);
  }
  function noise(at, dur, vol, f0, f1) {
    if (!ac) return; const T = ac.currentTime + at, n = ac.sampleRate * dur | 0, b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1;
    const s = ac.createBufferSource(), f = ac.createBiquadFilter(), a = ac.createGain(); s.buffer = b; f.type = 'lowpass'; f.frequency.setValueAtTime(f0, T); f.frequency.exponentialRampToValueAtTime(f1, T + dur);
    a.gain.setValueAtTime(vol, T); a.gain.exponentialRampToValueAtTime(.0001, T + dur); s.connect(f).connect(a).connect(out); s.start(T);
  }
  const honk = (at = 0, k = 1) => { tone('sawtooth', 300 * k, 390 * k, at, .13, .5, 950); tone('sawtooth', 430 * k, 250 * k, at + .12, .24, .6, 850); };
  const CHORD = [[392], [392, 415], [392, 494], [392, 494, 587], [370, 466, 554, 740], [392, 494, 587, 784, 988, 1175]];
  return {
    start, honk,
    prompt: () => { noise(0, 1.1, .16, 900, 180); tone('sine', 104, 50, 0, .5, .4); tone('triangle', 740, 740, .02, .3, .15); tone('triangle', 494, 494, .23, .55, .15); },
    blip: () => tone('sine', 1080, 1080, 0, .07, .12),
    launch: () => { noise(0, 1.4, .34, 2600, 160); tone('sine', 290, 64, 0, 1.1, .3); for (let i = 0; i < 9; i++) tone('sine', 240 + Math.random() * 240, 800, .3 + Math.random() * 2, .07, .05); },
    line: n => tone('triangle', 520 * Math.pow(1.19, n), 1040 * Math.pow(1.19, n), 0, .16, .2),
    land: tier => { tone('sine', 88, 44, 0, .55, .5); noise(0, .3 + tier * .12, .28, 1200, 90); CHORD[tier].forEach((f, i) => { tone('triangle', f, f, .12 + i * .09, .6, .2); tone('sine', f * 2, f * 2, .12 + i * .09, .35, .05); }); if (tier === 5) [.8, 1.1, 1.25, 1.55].forEach((a, i) => honk(a, [1, 1.2, .85, 1.35][i])); },
    beep: () => { tone('sine', 860, 860, 0, .07, .14); tone('sine', 860, 860, .12, .07, .14); },
    fail: () => { tone('sine', 215, 55, 0, .8, .35); noise(0, .6, .22, 700, 90); },
    finish: () => { [392, 494, 587, 784].forEach((f, i) => tone('triangle', f, f, i * .13, .7, .16)); },
    get muted() { return muted; },
    toggle: () => { muted = !muted; try { localStorage.setItem('uwk-muted', muted ? '1' : '0'); } catch {} if (out) out.gain.setTargetAtTime(muted ? 0 : .55, ac.currentTime, .03); return muted; },
  };
})();
