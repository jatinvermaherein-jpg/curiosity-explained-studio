/**
 * mech-kernel.test.mjs — Motion Kernel v2 acceptance tests (ADR-0021 + D2 spec §4 item 2).
 * Runs against the compiled kernel (tsc → /tmp/mkbuild).
 *
 * Covers: the five mechanical primitives, their laws, purity/determinism,
 * fail-loud behaviour, and THE COUPLING INVARIANT — every animated quantity of
 * the 15-part D2 mechanism recomputes from ONE master crank θ(t) alone.
 */
import {createRequire} from 'node:module';
import {createHash} from 'node:crypto';
const require = createRequire(import.meta.url);
// kernel resolves from the kit-local build dir (clean-checkout safe; KBUILD env override)
const KBUILD = process.env.KBUILD || new URL('../../build/kernel/', import.meta.url).pathname;
const K = require(KBUILD + 'mech-kernel.js');

let pass = 0, fail = 0;
const ok = (name, cond, extra = '') => { console.log(`${cond ? 'PASS' : 'FAIL'}  ${name} ${extra}`); cond ? pass++ : fail++; };
const near = (a, b, e = 1e-9) => Math.abs(a - b) <= e;

// ---------- 1. gearAngle ----------
{
  const g = K.gearAngle(1.0, 2.0, 0.5);
  ok('gearAngle law θ2=-ratio·θ1+φ', near(g, -2.0 * 1.0 + 0.5));
  ok('gearAngle reverses direction', K.gearAngle(0.1, 1) < 0);
  ok('gearAngle phase default 0', near(K.gearAngle(3, 0.5), -1.5));
  ok('gearAngle purity', near(K.gearAngle(1.234, 0.777, 0.1), K.gearAngle(1.234, 0.777, 0.1)));
  let threw = false; try { K.gearAngle(NaN, 1); } catch { threw = true; }
  ok('gearAngle fail-loud on non-finite', threw);
}

// ---------- 2. gearTeeth ----------
{
  const t = K.gearTeeth(24, 0.05);
  ok('gearTeeth pitchR = m·N/2', near(t.pitchR, 0.05 * 24 / 2));
  ok('gearTeeth radii order root<pitch<outer', t.rootR < t.pitchR && t.pitchR < t.outerR);
  ok('gearTeeth point count = 4N', t.points.length === 96);
  const a = JSON.stringify(K.gearTeeth(17, 0.03));
  const b = JSON.stringify(K.gearTeeth(17, 0.03));
  ok('gearTeeth determinism (byte-identical)', a === b);
  ok('gearTeeth profile inside [rootR, outerR]', t.points.every(p => {
    const r = Math.hypot(p.x, p.y);
    return r >= t.rootR - 1e-9 && r <= t.outerR + 1e-9;
  }));
  let threw = false; try { K.gearTeeth(2, 1); } catch { threw = true; }
  ok('gearTeeth fail-loud N<3', threw);
}

// ---------- 3. crankSliderPos ----------
{
  const s0 = K.crankSliderPos(0, 0.2, 1.0);
  ok('crankSlider θ=0 → x=r+l', near(s0.x, 1.2));
  const sPI = K.crankSliderPos(Math.PI, 0.2, 1.0);
  ok('crankSlider θ=π → x=l−r', near(sPI.x, 0.8));
  const sH = K.crankSliderPos(Math.PI / 2, 0.2, 1.0);
  ok('crankSlider θ=π/2 → x=√(l²−r²)', near(sH.x, Math.sqrt(1 - 0.04)));
  ok('crankSlider rodAngle law', near(sH.rodAngle, Math.asin(0.2)));
  ok('crankSlider pin on crank circle', near(Math.hypot(sH.pinX, sH.pinY), 0.2));
  let threw = false; try { K.crankSliderPos(0, 1.0, 0.5); } catch { threw = true; }
  ok('crankSlider fail-loud l<r', threw);
}

// ---------- 4. linkAngle ----------
{
  const chain = K.linkAngle({x: 0, y: 0, target: {x: 1, y: 1}}, [0.5, 0.5]);
  ok('linkAngle target→atan2', near(chain.angle, Math.PI / 4));
  ok('linkAngle joints accumulate lengths (reach=Σl, dir=toward target)',
     near(Math.hypot(chain.end.x, chain.end.y), 1.0) && near(chain.end.x, chain.end.y));
  const rigid = K.linkAngle({x: 1, y: 2, angle: 0}, [0.3, 0.7]);
  ok('linkAngle rigid chain (angle mode)', near(rigid.end.x, 2.0) && near(rigid.end.y, 2.0));
  ok('linkAngle points count = lengths+1', rigid.points.length === 3);
  let threw = false; try { K.linkAngle({x: 0, y: 0}, []); } catch { threw = true; }
  ok('linkAngle fail-loud empty lengths', threw);
}

// ---------- 5. dialNeedle ----------
{
  ok('dialNeedle = gearAngle reuse', K.dialNeedle(0.9, 3, 0.1) === K.gearAngle(0.9, 3, 0.1));
}

// ---------- 6. COUPLING INVARIANT (D2 spec §4 item 2) ----------
// The 15-part registry: each entry is fn(θ) → numeric pose state, and NOTHING
// else. If any part needed an independent parameter it could not live here.
{
  const C = { // fixed scene constants (geometry, NOT animation state)
    N: [24, 16, 32, 12], module: 0.05, phases: [0, 0.13, 0.31, 0.52],
    r: 0.2, l: 1.0, dialRatio: -2.4, beltRatio: 0.6, esc: 1.1,
  };
  const parts = {
    '01 gear drive':        (th) => th,                                        // = θ(t)
    '02 gear 2':            (th) => K.gearAngle(th, C.N[0] / C.N[1], C.phases[1]),
    '03 gear 3':            (th) => K.gearAngle(K.gearAngle(th, C.N[0] / C.N[1], C.phases[1]), C.N[1] / C.N[2], C.phases[2]),
    '04 gear 4':            (th) => K.gearAngle(K.gearAngle(K.gearAngle(th, C.N[0] / C.N[1], C.phases[1]), C.N[1] / C.N[2], C.phases[2]), C.N[2] / C.N[3], C.phases[3]),
    '05 crank wheel':       (th) => th,
    '06 connecting rod':    (th) => K.crankSliderPos(th, C.r, C.l).rodAngle,
    '07 piston':            (th) => K.crankSliderPos(th, C.r, C.l).x,
    '08 flywheel':          (th) => th,
    '09 lever':             (th) => K.linkAngle({x: -0.6, y: 0, target: {x: K.crankSliderPos(th, C.r, C.l).pinX, y: K.crankSliderPos(th, C.r, C.l).pinY}}, [0.6]).angle,
    '10 link A':            (th) => K.linkAngle({x: 0, y: 0.5, target: {x: K.crankSliderPos(th, C.r, C.l).x, y: 0}}, [0.4, 0.4]).angle,
    '11 link B':            (th) => K.linkAngle({x: 0, y: 0.5, target: {x: K.crankSliderPos(th, C.r, C.l).x, y: 0}}, [0.4, 0.4]).end.x,
    '12 dial face (static)': () => 0,
    '13 dial needle':       (th) => K.dialNeedle(K.gearAngle(th, C.N[0] / C.N[1], C.phases[1]), C.dialRatio),
    '14 belt wheel':        (th) => K.gearAngle(th, C.beltRatio, 0.77),
    '15 escapement':        (th) => K.linkAngle({x: 0.9, y: 0, angle: th * C.esc}, [0.25]).angle,
  };
  const names = Object.keys(parts);
  ok('registry has 15 parts', names.length === 15, `(${names.length})`);

  // θ(t): smooth ramp — the ONLY time-dependent input in the system
  const theta = (f) => {
    const u = Math.min(f / 120, 1);
    return 4.0 * (u * u * (3 - 2 * u)) + 0.02 * f; // smoothstep ramp + residual motion
  };

  // (a) every part evaluates from θ alone at sample frames
  const frames = Array.from({length: 50}, (_, i) => i * 3);
  let allFinite = true;
  for (const n of names) {
    for (const f of frames) {
      const v = parts[n](theta(f));
      if (!Number.isFinite(v)) allFinite = false;
    }
  }
  ok('all 15 parts finite across θ(t) trace', allFinite);

  // (b) determinism: full trace twice → sha256-identical
  const trace = () => createHash('sha256').update(JSON.stringify(
    frames.map(f => names.map(n => parts[n](theta(f))))
  )).digest('hex');
  ok('coupling trace deterministic (sha256)', trace() === trace());

  // (c) reconstruction law: each part value at θ* equals its closed form from θ*
  //     (i.e. no hidden state carried between calls)
  for (const f of [10, 137, 290]) {
    const th = theta(f);
    ok(`reconstruction @f${f} piston`, near(parts['07 piston'](th), K.crankSliderPos(th, C.r, C.l).x));
    ok(`reconstruction @f${f} needle`, near(parts['13 dial needle'](th), K.dialNeedle(K.gearAngle(th, C.N[0] / C.N[1], C.phases[1]), C.dialRatio)));
    ok(`reconstruction @f${f} gear2`, near(parts['02 gear 2'](th), K.gearAngle(th, C.N[0] / C.N[1], C.phases[1])));
  }

  // (d) explicit law checks on the chain: gear ratios telescope correctly
  const th = 1.7;
  const g4 = parts['04 gear 4'](th);
  const manual = -C.N[2] / C.N[3] * (-C.N[1] / C.N[2] * (-C.N[0] / C.N[1] * th + C.phases[1]) + C.phases[2]) + C.phases[3];
  ok('gear train telescoping law', near(g4, manual));
}

console.log(`\n${pass} passed, ${fail} failed`);
process.exit(fail ? 1 : 0);
