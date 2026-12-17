// verify.mjs — A3 (Claude 1) verification of src/tests/scene-gearcrank.ts. Read-only on production/**; writes only to ./out.
// Usage: node verify.mjs            → exits 1 on any FAIL. Evidence labels are in the printed names.
import esbuild from 'esbuild'; import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module'; import { spawnSync } from 'node:child_process';
const HERE = path.dirname(fileURLToPath(import.meta.url)), OUT = process.env.VOUT || path.join(HERE, 'out'); fs.mkdirSync(OUT, { recursive: true });
const KIT = process.env.KIT || path.join(HERE, '../../production/kits/mechanism-kit/src'); const SCENE = path.join(KIT, 'tests/scene-gearcrank.ts');
esbuild.buildSync({ entryPoints: [SCENE], bundle: true, format: 'cjs', platform: 'node', outfile: path.join(OUT, 'scene.cjs'), logLevel: 'error' });
esbuild.buildSync({ entryPoints: [path.join(KIT, 'kernel/mech-kernel.ts')], bundle: true, format: 'cjs', platform: 'node', outfile: path.join(OUT, 'kernel.cjs'), logLevel: 'error' });
const require = createRequire(import.meta.url); const S = require(path.join(OUT, 'scene.cjs')), K = require(path.join(OUT, 'kernel.cjs'));
let pass = 0, fail = 0; const ok = (n, c, x = '') => { console.log(`${c ? 'PASS' : 'FAIL'}  ${n} ${x}`); c ? pass++ : fail++; }; const near = (a, b, e = 1e-9) => Math.abs(a - b) <= e;
const TAU = Math.PI * 2, sha = (s) => crypto.createHash('sha256').update(s).digest('hex');
const SRC = fs.readFileSync(SCENE, 'utf8');

/* ---- 1. COUPLING INVARIANT (every part = pure function of θ) ---- */
{
  ok('registry covers every animated part (10) with ids 01..10', S.PARTS_REGISTER.length === 10 && S.PARTS_REGISTER.every((p, i) => p.id === String(i + 1).padStart(2, '0')));
  ok('every registry pose fn takes exactly ONE argument (θ)', S.PARTS_REGISTER.every((p) => p.pose.length === 1));
  const forbidden = /Date\.|Math\.random|performance\.|useCurrentFrame|\bframe\b|setTimeout|let\s+[a-zA-Z_]+\s*=\s*0;\s*\/\/ state/;
  const code = SRC.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\/\/.*$/gm, '');
  ok('scene source has no time/frame/random/state tokens', !forbidden.test(code), forbidden.exec(code)?.[0] ?? '');
  ok('scene source has no module-level mutable state (no top-level `let`)', !/^let\s/m.test(code));
  const th = [0, 0.37, 1.9, 4.4, 9.1, 18.8];
  const seq = th.map((t) => S.poseSnapshot(t)), rnd = [...th].reverse().map((t) => S.poseSnapshot(t)).reverse();
  ok('pose independent of call order / history (forward vs reversed evaluation)', seq.every((s, i) => s === rnd[i]));
  const regTrace = (t) => S.PARTS_REGISTER.map((p) => p.pose(t));
  ok('registry reconstruction: each part equals its closed form from θ alone', th.every((t) => {
    const cs = K.crankSliderPos(t + Math.PI, S.CRANK_R, S.ROD_L), g2 = K.gearAngle(t, 20 / 30, S.PH.G2), g3 = K.gearAngle(g2, 12 / 24, S.PH.G3), g4 = K.gearAngle(g3, 24 / 18, S.PH.G4);
    const want = [t, t, t, Math.PI - cs.rodAngle, cs.x, g2, g2, g3, g4, g4]; return regTrace(t).every((v, i) => v === want[i]);
  }));
}

/* ---- 2. KINEMATIC LAWS ---- */
{
  const w = (f, t, h = 1e-6) => (f(t + h) - f(t - h)) / (2 * h);
  const t0 = 1.234;
  ok('ω(G2)/ω(G1) = −N1/N2 = −20/30', near(w(S.angleG2, t0) / w(S.angleG1, t0), -20 / 30, 1e-6));
  ok('ω(G3)/ω(G2b) = −12/24', near(w(S.angleG3, t0) / w(S.angleG2, t0), -12 / 24, 1e-6));
  ok('ω(G4)/ω(G3) = −24/18', near(w(S.angleG4, t0) / w(S.angleG3, t0), -24 / 18, 1e-6));
  ok('overall G4/G1 = −(20/30)(12/24)(24/18) (3 meshes → reversed)', near(w(S.angleG4, t0), -(20 / 30) * (12 / 24) * (24 / 18), 1e-6));
  let maxErr = 0, minX = 9, maxX = -9, inCyl = true;
  for (let k = 0; k <= 720; k++) {
    const t = (k / 720) * TAU * 3, P = S.poseAt(t), cs = K.crankSliderPos(t + Math.PI, S.CRANK_R, S.ROD_L);
    maxErr = Math.max(maxErr, Math.abs(Math.atan2(P.rod.to[1] - P.rod.from[1], P.rod.to[0] - P.rod.from[0]) - P.rod.angle) % TAU); // registry rod angle = geometric direction
    const rl = Math.hypot(P.rod.to[0] - P.rod.from[0], P.rod.to[1] - P.rod.from[1]); maxErr = Math.max(maxErr, Math.abs(rl - S.ROD_L));
    const ld = K.linkAngle({ x: P.rod.from[0], y: P.rod.from[1], target: { x: P.rod.to[0], y: P.rod.to[1] } }, [S.ROD_L]); // independent kernel primitive
    maxErr = Math.max(maxErr, Math.hypot(ld.end.x - P.rod.to[0], ld.end.y - P.rod.to[1]));
    minX = Math.min(minX, cs.x); maxX = Math.max(maxX, cs.x);
    const [x0, x1] = [P.piston.c[0] - 0.08, P.piston.c[0] + 0.08]; if (x0 < -0.92 || x1 > -0.26) inCyl = false;
  }
  ok('rod length constant & consistent with kernel linkAngle (max error < 1e-9)', maxErr < 1e-9, `(${maxErr.toExponential(1)})`);
  ok('piston stroke = 2r and x ∈ [l−r, l+r]', near(maxX - minX, 2 * S.CRANK_R, 1e-3) && near(minX, S.ROD_L - S.CRANK_R, 1e-3) && near(maxX, S.ROD_L + S.CRANK_R, 1e-3));
  ok('piston stays inside the cylinder over 3 revolutions', inCyl);
}

/* ---- 3. GEOMETRY: polygons, meshing, clearance ---- */
const inside = (pt, P) => { let w = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [xi, yi] = P[i], [xj, yj] = P[j]; if ((yi > pt[1]) !== (yj > pt[1]) && pt[0] < ((xj - xi) * (pt[1] - yi)) / (yj - yi) + xi) w = !w; } return w; };
const dEdge = (pt, P) => { let m = 1e9; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length], vx = b[0] - a[0], vy = b[1] - a[1], t = Math.max(0, Math.min(1, ((pt[0] - a[0]) * vx + (pt[1] - a[1]) * vy) / (vx * vx + vy * vy))); m = Math.min(m, Math.hypot(pt[0] - a[0] - t * vx, pt[1] - a[1] - t * vy)); } return m; };
const dense = (P, n = 4) => { const o = []; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length]; for (let s = 0; s < n; s++) o.push([a[0] + ((b[0] - a[0]) * s) / n, a[1] + ((b[1] - a[1]) * s) / n]); } return o; };
const segX = (a, b, c, d) => { const o = (p, q, r) => Math.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])); return o(a, b, c) !== o(a, b, d) && o(c, d, a) !== o(c, d, b); };
const polyOverlap = (A, B) => { for (let i = 0; i < A.length; i++) for (let j = 0; j < B.length; j++) if (segX(A[i], A[(i + 1) % A.length], B[j], B[(j + 1) % B.length])) return true; return inside(A[0], B) || inside(B[0], A); };
const penetration = (A, B) => { let m = 0; for (const p of dense(B)) if (inside(p, A)) m = Math.max(m, dEdge(p, A)); for (const p of dense(A)) if (inside(p, B)) m = Math.max(m, dEdge(p, B)); return m; };
const toPoly = (e) => { const s = e.shape; if (s[0] === 'box') return [[s[1], s[3]], [s[2], s[3]], [s[2], s[4]], [s[1], s[4]]];
  if (s[0] === 'circle') return Array.from({ length: 64 }, (_, i) => [s[1] + s[3] * Math.cos((i / 64) * TAU), s[2] + s[3] * Math.sin((i / 64) * TAU)]);
  const [x1, y1, x2, y2, hw] = s.slice(1), L = Math.hypot(x2 - x1, y2 - y1) || 1, nx = (-(y2 - y1) / L) * hw, ny = ((x2 - x1) / L) * hw; return [[x1 + nx, y1 + ny], [x2 + nx, y2 + ny], [x2 - nx, y2 - ny], [x1 - nx, y1 - ny]]; };
{
  const pairs = [['G1', 'G2', 20, 30], ['G2b', 'G3', 12, 24], ['G3', 'G4', 24, 18]]; const M = S.M;
  for (const [a, b] of pairs) { let mx = 0, n = 0; const T = TAU * 3, steps = 2160;
    for (let k = 0; k < steps; k++) { const t = (k / steps) * T; mx = Math.max(mx, penetration(S.gearPolygon(a, t), S.gearPolygon(b, t))); n++; }
    ok(`mesh ${a}–${b}: max tooth interpenetration over 3 θ-revolutions = 0`, mx === 0, `(${(mx / M).toFixed(3)} module, ${n} poses)`); }
  // sensitivity control: the same test must CATCH a wrong assembly phase
  { const g = S.GEARS; const bad = (t) => { const gt = K.gearTeeth(30, S.M).points, a = K.gearAngle(t, 20 / 30, S.PH.G2 + Math.PI / 30), c = Math.cos(a), s = Math.sin(a); return gt.map((p) => [g[1].c[0] + p.x * c - p.y * s, g[1].c[1] + p.x * s + p.y * c]); };
    let mx = 0; for (let k = 0; k < 720; k++) mx = Math.max(mx, penetration(S.gearPolygon('G1', (k / 720) * TAU), bad((k / 720) * TAU)));
    ok('control: half-tooth phase error IS detected by the interpenetration test', mx > 0.3 * M, `(${(mx / M).toFixed(2)} module)`); }
  // generic clash test: every pair of parts whose z ranges intersect must not overlap in plan (gears use exact polygons)
  const T = 360; let clashes = []; const polyOf = (e, t) => (/^G(1|2|2b|3|4)$/.test(e.name) ? S.gearPolygon(e.name, t) : toPoly(e));
  for (let k = 0; k < T; k++) { const t = (k / T) * TAU * 3, tab = S.depthTable(t);
    for (let i = 0; i < tab.length; i++) for (let j = i + 1; j < tab.length; j++) { const A = tab[i], B = tab[j]; if (A.z1 <= B.z0 || B.z1 <= A.z0) continue; if (A.name === 'plate' || B.name === 'plate') continue;
      if (polyOverlap(polyOf(A, t), polyOf(B, t))) clashes.push(`${A.name}|${B.name}@θ=${t.toFixed(2)}`); } }
  ok('no plan-view clash between any two parts sharing a z-range (360 θ samples)', clashes.length === 0, clashes.slice(0, 3).join('; '));
}

/* ---- 4. DEPTH AUDIT (rev-C exact geometry, run on THIS scene's table at 48 θ samples; tool logic copied, table swapped) ---- */
{
  const EPS = 1e-9; const inBox = (cx, cy, bx) => cx >= bx[0] && cx <= bx[1] && cy >= bx[2] && cy <= bx[3];
  const segBox = (s, bx) => { const [x1, y1, x2, y2, hw] = s; if (inBox(x1, y1, bx) || inBox(x2, y2, bx)) return true;
    for (const [ax, ay, bx2, by2] of [[x1, y1, x2, y2], [x1 - hw, y1, x2 - hw, y2], [x1 + hw, y1, x2 + hw, y2], [x1, y1 - hw, x2, y2 - hw], [x1, y1 + hw, x2, y2 + hw]])
      for (const [cx, cy, dx, dy] of [[bx[0], bx[2], bx[1], bx[2]], [bx[1], bx[2], bx[1], bx[3]], [bx[1], bx[3], bx[0], bx[3]], [bx[0], bx[3], bx[0], bx[2]]]) { const d = (bx2 - ax) * (dy - cy) - (by2 - ay) * (dx - cx); if (Math.abs(d) < 1e-12) continue; const t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / d, u = ((cx - ax) * (by2 - ay) - (cy - ay) * (bx2 - ax)) / d; if (t >= 0 && t <= 1 && u >= 0 && u <= 1) return true; } return false; };
  const segCircle = (s, c) => { const [x1, y1, x2, y2, hw] = s, [cx, cy, r] = c, vx = x2 - x1, vy = y2 - y1, t = Math.max(0, Math.min(1, ((cx - x1) * vx + (cy - y1) * vy) / (vx * vx + vy * vy || 1))); return Math.hypot(cx - (x1 + t * vx), cy - (y1 + t * vy)) <= r + hw; };
  const segSeg = (a, b) => segX([a[0], a[1]], [a[2], a[3]], [b[0], b[1]], [b[2], b[3]]);
  const hits = (ta, pa, tb, pb) => { const pair = [ta, tb].sort().join('+');
    if (pair === 'box+box') return !(pa[1] < pb[0] || pb[1] < pa[0] || pa[3] < pb[2] || pb[3] < pa[2]);
    if (pair === 'circle+circle') return Math.hypot(pa[0] - pb[0], pa[1] - pb[1]) <= pa[2] + pb[2] + EPS;
    if (pair === 'box+circle') { const c = ta === 'circle' ? pa : pb, bx = ta === 'box' ? pa : pb, nx = Math.max(bx[0], Math.min(c[0], bx[1])), ny = Math.max(bx[2], Math.min(c[1], bx[3])); return Math.hypot(c[0] - nx, c[1] - ny) <= c[2] + EPS; }
    if (pair === 'box+seg') return ta === 'seg' ? segBox(pa, pb) : segBox(pb, pa); if (pair === 'circle+seg') return ta === 'seg' ? segCircle(pa, pb) : segCircle(pb, pa); return segSeg(pa, pb); };
  const ties = new Set(S.DECLARED_TIES.map(([a, b]) => [a, b].sort().join('|')));
  let strict = 0, tied = 0, bad = [];
  for (let k = 0; k < 48; k++) { const tab = S.depthTable((k / 48) * TAU * 3);
    for (let i = 0; i < tab.length; i++) for (let j = i + 1; j < tab.length; j++) { const A = tab[i], B = tab[j]; if (!hits(A.shape[0], A.shape.slice(1), B.shape[0], B.shape.slice(1))) continue;
      const key = [A.name, B.name].sort().join('|'), disjoint = A.z1 < B.z0 - EPS || B.z1 < A.z0 - EPS;
      if (disjoint) { const frontIsA = A.z0 > B.z1, drawnOK = frontIsA ? A.draw >= B.draw : B.draw >= A.draw; if (drawnOK) strict++; else bad.push(`${A.name}/${B.name}: order contradicts z`); }
      else if (ties.has(key)) tied++; else bad.push(`undeclared tie ${key}`); } }
  ok('depth-audit: painter order matches z for every overlapping pair; ties only declared ones', bad.length === 0, `(${strict} strict-OK, ${tied} declared-tie hits over 48 poses) ${[...new Set(bad)].slice(0, 4).join('; ')}`);
}

/* ---- 5. POSE SNAPSHOT (deterministic pose at fixed θ) ---- */
{
  const TH = [0, 0.7, Math.PI / 2, Math.PI, 4.2, TAU * 3.1], snap = TH.map(S.poseSnapshot).join('\n'), h = sha(snap);
  const GOLDEN = process.env.GOLDEN_UPDATE ? h : fs.readFileSync(path.join(HERE, 'golden-pose.sha256'), 'utf8').trim();
  if (process.env.GOLDEN_UPDATE) fs.writeFileSync(path.join(HERE, 'golden-pose.sha256'), h + '\n');
  fs.writeFileSync(path.join(OUT, 'pose-snapshot.txt'), snap + '\n');
  ok('pose snapshot at 6 fixed θ matches the golden sha256', h === GOLDEN, h.slice(0, 16));
  const r = spawnSync(process.execPath, ['-e', `const S=require(${JSON.stringify(path.join(OUT, 'scene.cjs'))});const T=${JSON.stringify(TH)};process.stdout.write(require('crypto').createHash('sha256').update(T.map(S.poseSnapshot).join('\\n')).digest('hex'))`], { encoding: 'utf8' });
  ok('snapshot identical in a fresh process', r.stdout === h);
}
console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
