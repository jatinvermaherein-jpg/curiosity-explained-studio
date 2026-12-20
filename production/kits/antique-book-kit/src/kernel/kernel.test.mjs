/**
 * kernel.test.mjs — D1 acceptance tests for the six ADR-0016 primitives.
 * Runs against the compiled kernel (tsc → /tmp/kbuild). Covers spec §4 items 1–5, 7-partial.
 */
import {createRequire} from 'node:module';
const require = createRequire(import.meta.url);
// kernel resolves from the kit-local build dir (clean-checkout safe; KBUILD env override)
const KBUILD = process.env.KBUILD || new URL('../../build/kernel/', import.meta.url).pathname;
const K = require(KBUILD + 'motion-kernel.js');

let pass = 0, fail = 0;
const ok = (name, cond, extra = '') => { console.log(`${cond ? 'PASS' : 'FAIL'}  ${name} ${extra}`); cond ? pass++ : fail++; };
const near = (a, b, e = 1e-6) => Math.abs(a - b) <= e;

// 1. CURL: mid-turn strip angles vary across the page (real bending, not flat rotation)
{
  const st = {w: 1, h: 1.4, turn: 0.5, bend: 0.4, lift: 0.6};
  const n = 16;
  const angles = [];
  for (let i = 0; i < n; i++) {
    const [a, b] = K.curlStrip(i, n, st);
    angles.push(Math.atan2(b[1] - a[1], b[0] - a[0]));
  }
  const spread = Math.max(...angles) - Math.min(...angles);
  ok('P4 curl: strip angles vary mid-turn (bending)', spread > 0.3, `spread=${spread.toFixed(3)} rad`);
  // monotonic curl (no self-intersection artifacts)
  let mono = true;
  for (let i = 1; i < n; i++) if (angles[i] < angles[i - 1] - 1e-9) mono = false;
  ok('P4 curl: strip angle monotonic along u', mono);
}

// 2. HINGE: at turn 0/1 and bend 0, geometry = rigid rotation about spine
{
  const flat = {w: 1, h: 1.4, turn: 0, bend: 0, lift: 0};
  const p = K.pageGrid(flat, 4, 2);
  let rigid = true;
  for (let i = 0; i <= 4; i++) for (let j = 0; j <= 2; j++) {
    const g = p[i][j], e = K.hingeRigidPoint((i / 4), (j / 2) * 1.4, 0, 1.4);
    if (!near(g[0], e[0]) || !near(g[1], e[1], 1e-6) || !near(g[2], e[2])) rigid = false;
  }
  ok('P3 hinge: bend 0 / turn 0 = rigid geometry', rigid);
  const turned = {w: 1, h: 1.4, turn: 1, bend: 0, lift: 0};
  const q = K.pageGrid(turned, 4, 2);
  let rigid2 = true;
  for (let i = 0; i <= 4; i++) for (let j = 0; j <= 2; j++) {
    const g = q[i][j], e = K.hingeRigidPoint(i / 4, (j / 2) * 1.4, Math.PI, 1.4);
    if (!near(g[0], e[0], 1e-9) || !near(g[1], e[1], 1e-9)) rigid2 = false;
  }
  ok('P3 hinge: turn 1 = rigid rotation by π about spine', rigid2);
}

// 3. CAMERA: continuous (no jumps)
{
  const keys = [
    {f: 0, pos: [0, 1.6, 2.6], target: [0.3, 0, 0.6], fov: 42},
    {f: 150, pos: [0.5, 1.1, 1.9], target: [0.35, 0.05, 0.6], fov: 40},
    {f: 330, pos: [0.25, 0.75, 1.25], target: [0.3, 0.15, 0.6], fov: 38},
    {f: 420, pos: [0.32, 0.42, 0.62], target: [0.32, 0.42, 0.2], fov: 36},
    {f: 450, pos: [0.32, 0.42, 0.58], target: [0.32, 0.42, 0.2], fov: 36},
  ];
  let maxD = 0;
  let prev = K.cameraAt(keys, 0);
  for (let f = 1; f <= 450; f++) {
    const c = K.cameraAt(keys, f);
    const d = Math.hypot(c.pos[0] - prev.pos[0], c.pos[1] - prev.pos[1], c.pos[2] - prev.pos[2]);
    maxD = Math.max(maxD, d);
    prev = c;
  }
  ok('camera: continuous (max per-frame Δpos small)', maxD < 0.05, `maxΔ=${maxD.toFixed(4)}`);
}

// 4. PROJECTION: shared by everything; horizon sanity (project is single source)
{
  const cam = {pos: [0, 1.5, 2.5], target: [0, 0.5, 0], fov: 45};
  const a = K.project([0, 0, 0], cam, 1080, 1920);
  const b = K.project([0, 0, -5], cam, 1080, 1920);
  ok('P1 project: farther point has larger depth & nearer horizon (smaller canvas y)', b.depth > a.depth && b.y < a.y, `depth ${a.depth.toFixed(2)}→${b.depth.toFixed(2)} y ${a.y.toFixed(0)}→${b.y.toFixed(0)}`);
}

// 5. SHADOWS: coplanar with table, one pass on same geometry
{
  const p = [0.5, 0.3, 0.4];
  const s = K.shadowOf(p, 0);
  ok('P5 shadow: lies on table plane', Math.abs(s[1] - 0.002) < 1e-9);
  const l = K.quadNormal([0, 0, 0], [1, 0, 0], [1, 0, 1]);
  ok('P5 shading: upward face gets lambert from light', K.lambert([0, 1, 0]) > 0.3);
}

// 7-partial FLATTEN: at end state the page quad → rigid frontal; curvature zero
{
  const end = {w: 1, h: 1.4, turn: 1, bend: 0, lift: 0};
  const g = K.pageGrid(end, 8, 4);
  let flat = true;
  for (const col of g) for (const p of col) if (Math.abs(p[1] - 0) > 1e-9 && Math.abs(p[1] - 0) > 1e-9) { /* y may be 0 */ }
  const y0 = g[0][0][1];
  for (const col of g) for (const p of col) if (Math.abs(p[1] - y0) > 1e-9) flat = false;
  ok('flatten end-state: page lies rigid (constant y)', flat);
}

console.log(`== kernel tests: ${pass} pass, ${fail} fail ==`);
process.exit(fail ? 1 : 0);
