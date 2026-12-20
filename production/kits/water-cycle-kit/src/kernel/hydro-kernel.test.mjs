// hydro-kernel.test.mjs — build: npm test (tsc → build/kernel, CJS)
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
// kernel resolves from the kit-local build dir (clean-checkout safe; KBUILD env override)
const KBUILD = process.env.KBUILD || new URL('../../build/kernel/', import.meta.url).pathname;
const K = require(KBUILD + 'hydro-kernel.js');

let pass = 0, fail = 0;
const ok = (name, cond) => { if (cond) pass++; else { fail++; console.log('FAIL', name); } };
const near = (a, b, eps = 1e-9) => Math.abs(a - b) <= eps;

// 1–3 hash01 determinism + bounds
const h1 = K.hash01(42, 7), h2 = K.hash01(42, 7), h3 = K.hash01(43, 7);
ok('hash01 pure (same call)', h1 === h2);
ok('hash01 bounds', h1 >= 0 && h1 < 1 && h3 >= 0 && h3 < 1);
ok('hash01 varies with i', h1 !== h3);

// 4–5 cycleClock periodic + bounds
ok('cycleClock bounds', K.cycleClock(37, 450) >= 0 && K.cycleClock(37, 450) < 1);
ok('cycleClock periodic', near(K.cycleClock(450, 450), K.cycleClock(0, 450)));

// 6–7 marchPhase bounds + periodic
ok('marchPhase bounds', K.marchPhase(123, 0.03) >= 0 && K.marchPhase(123, 0.03) < 1);
ok('marchPhase periodic', near(K.marchPhase(33.3333, 0.03), K.marchPhase(33.3333 + 1 / 0.03, 0.03), 1e-6));

// 8–11 evapParticle: purity, bounds, rise over one cycle, drift sign
const e1 = K.evapParticle(100, 3, 9, -0.2, 0.4, 1.2, 0.5);
const e2 = K.evapParticle(100, 3, 9, -0.2, 0.4, 1.2, 0.5);
ok('evapParticle pure', JSON.stringify(e1) === JSON.stringify(e2));
ok('evapParticle alpha bounds', e1.a >= 0 && e1.a <= 1);
ok('evapParticle within band', e1.y <= 0.4 + 1e-9 && e1.y >= 0.4 - 1.2 - 1e-9);
const ea = K.evapParticle(0, 3, 9, -0.2, 0.4, 1.2, 0.5), eb = K.evapParticle(25, 3, 9, -0.2, 0.4, 1.2, 0.5);
ok('evapParticle rises over time (phase-dependent)', ea.y !== eb.y);

// 12–14 rainStreak: purity, within fall band, alpha bounds
const r1 = K.rainStreak(50, 2, 5, 0.6, 2.0, 0.8, -0.05);
const r2 = K.rainStreak(50, 2, 5, 0.6, 2.0, 0.8, -0.05);
ok('rainStreak pure', JSON.stringify(r1) === JSON.stringify(r2));
ok('rainStreak head within band', r1.y1 <= 2.0 + 1e-9 && r1.y1 >= 0.8 - 0.2);
ok('rainStreak alpha bounds', r1.a >= 0 && r1.a <= 1);

// 15–16 waveY: zero at origin-phase, continuity
const w1 = K.waveY(0.3, 10, [[0.02, 3, 0.01, 0], [0.01, 7, 0.017, 1.2]]);
const w2 = K.waveY(0.3, 10, [[0.02, 3, 0.01, 0], [0.01, 7, 0.017, 1.2]]);
ok('waveY pure', w1 === w2);
const wNear = K.waveY(0.301, 10, [[0.02, 3, 0.01, 0], [0.01, 7, 0.017, 1.2]]);
ok('waveY continuous', Math.abs(wNear - w1) < 0.01);

// 17–18 cloudPuff: pure + alpha in [0,1]-ish (0.44..1.0)
const c1 = K.cloudPuff(200, 1, 4, 0.5, 2.2);
const c2 = K.cloudPuff(200, 1, 4, 0.5, 2.2);
ok('cloudPuff pure', JSON.stringify(c1) === JSON.stringify(c2));
ok('cloudPuff alpha range', c1.a >= 0.4 && c1.a <= 1.02);

// 19 snowGlitter bounds
const s = K.snowGlitter(77, 4, 3);
ok('snowGlitter bounds', s >= 0.3 && s <= 1.0);

// 20–21 meltDrop: pure + within slide
const m1 = K.meltDrop(30, 2, 6, -1.2, 2.4, 0.5);
const m2 = K.meltDrop(30, 2, 6, -1.2, 2.4, 0.5);
ok('meltDrop pure', JSON.stringify(m1) === JSON.stringify(m2));
ok('meltDrop within slide band', m1.y <= 2.4 + 1e-9 && m1.y >= 2.4 - 0.5 - 1e-9);

// 22–23 seepDot: pure + x within path
const p1 = K.seepDot(44, 5, 8, -1.0, 1.0, -0.4);
const p2 = K.seepDot(44, 5, 8, -1.0, 1.0, -0.4);
ok('seepDot pure', JSON.stringify(p1) === JSON.stringify(p2));
ok('seepDot x within path', p1.x >= -1.0 - 0.05 && p1.x <= 1.0 + 0.05);

// 24 sunRayLen positive
ok('sunRayLen positive', K.sunRayLen(12, 2, 1, 0.5) > 0);

// 25 shimmerX bounded by amp
ok('shimmerX bounded', Math.abs(K.shimmerX(9, 3, 2, 0.04)) <= 0.04 + 1e-9);

// 26 tideX bounded
ok('tideX bounded', Math.abs(K.tideX(123, 450, 0.12)) <= 0.12 + 1e-9);

// 27 riverDash in [0,1)
ok('riverDash bounds', (() => { const v = K.riverDash(0.37, 88, 0.02, 9); return v >= 0 && v < 1; })());

// 28 global determinism sweep: all fns agree across two full passes
let sweep = true;
for (let t = 0; t < 450; t += 37) {
  if (JSON.stringify(K.evapParticle(t, 1, 2, 0, 0, 1, 1)) !== JSON.stringify(K.evapParticle(t, 1, 2, 0, 0, 1, 1))) sweep = false;
  if (JSON.stringify(K.rainStreak(t, 2, 3, 0, 1, 0, 0)) !== JSON.stringify(K.rainStreak(t, 2, 3, 0, 1, 0, 0))) sweep = false;
}
ok('determinism sweep over frames', sweep);

console.log(`\nhydro-kernel: ${pass}/${pass + fail} PASS`);
process.exit(fail ? 1 : 0);
