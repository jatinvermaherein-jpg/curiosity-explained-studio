/**
 * motion-kernel.ts — ADR-0016 primitives P1–P5 for D1 Antique Book (Session-003).
 * SIX primitives ONLY. Camera = target fn, not a primitive. Everything is a pure
 * function of its inputs → deterministic rendering. Coordinates: x right, y up,
 * z toward viewer; table plane y=0; spine = z axis at (x=0, y≈0).
 */
export type Vec3 = [number, number, number];
export type Vec2 = [number, number];

/* ---------- P1: ONE projection for vertices AND shadows ---------- */
export type Camera = { pos: Vec3; target: Vec3; fov: number; up?: Vec3 };
export type Projected = { x: number; y: number; depth: number };

const sub = (a: Vec3, b: Vec3): Vec3 => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a: Vec3, b: Vec3) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a: Vec3, b: Vec3): Vec3 => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const norm = (a: Vec3): Vec3 => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

export function project(p: Vec3, cam: Camera, vw: number, vh: number): Projected {
  const v = viewOf(p, cam);
  const f = (vh / 2) / Math.tan((cam.fov * Math.PI) / 360);
  return { x: vw / 2 + (v.vx / v.vz) * f, y: vh / 2 - (v.vy / v.vz) * f, depth: v.vz };
}

/** View-space coordinates (for near-plane clipping before projection). */
export function viewOf(p: Vec3, cam: Camera): {vx: number; vy: number; vz: number} {
  const fwd = norm(sub(cam.target, cam.pos));
  const right = norm(cross(fwd, cam.up ?? [0, 1, 0]));
  const upv = cross(right, fwd);
  const d = sub(p, cam.pos);
  return {vx: dot(d, right), vy: dot(d, upv), vz: dot(d, fwd)};
}

/* ---------- P3: hinge = rigid rotation about the spine axis (z axis) ---------- */
export function rotateAboutSpine(p: Vec3, angle: number): Vec3 {
  const c = Math.cos(angle), s = Math.sin(angle);
  return [p[0] * c - p[1] * s, p[0] * s + p[1] * c, p[2]];
}

/* ---------- P2/P4: page geometry with bend + strip-mesh curl ----------
 * state.turn ∈ [0,1] → Θ = π·smoothturn (page flips left).
 * state.bend ∈ [0,1] → crosswise bow amplitude (cover flex / paper bend).
 * state.lift ∈ [0,1] → mid-turn arc lift (paper rising).
 * Curl law (parametric, bounded — tuxbooks-method class): the strip at distance u
 * from the spine rotates by θ(u) = Θ·(1 − lag(t)·(1−u/w)), lag peaks mid-turn and
 * vanishes at the ends → continuous bending during motion, rigid at t=0 and t=1.
 */
export type PageState = { w: number; h: number; turn: number; bend: number; lift: number; rigid?: number };

export function turnAngle(u: number, st: PageState): number {
  const s = Math.min(1, Math.max(0, u / st.w));
  const t = st.turn;
  const lag = 4 * t * (1 - t) * 0.55 * (1 - (st.rigid ?? 0)); // curl amplitude; rigid→1 kills lag
  const Theta = Math.PI * t * t * (3 - 2 * t); // smoothstep turn 0→π
  return Theta * (1 - lag * (1 - s));
}

function pointAt(u: number, v: number, st: PageState): Vec3 {
  const th = turnAngle(u, st);
  const s = Math.min(1, Math.max(0, u / st.w));
  const liftArc = st.lift * 0.22 * st.w * Math.sin(Math.PI * s) * 4 * st.turn * (1 - st.turn);
  const bow = st.bend * 0.10 * st.w * Math.sin(Math.PI * s) * Math.sin(Math.PI * Math.min(1, Math.max(0, v / st.h)));
  // rest point (u, 0, v) → rotate about spine, then bow along the sheet normal (−sinθ, cosθ, 0)
  const x = u * Math.cos(th) - bow * Math.sin(th);
  const y = u * Math.sin(th) + liftArc + bow * Math.cos(th);
  return [x, y, v];
}

/** P2: full vertex grid (nx+1)×(ny+1) of the deformed sheet. */
export function pageGrid(st: PageState, nx = 24, ny = 8): Vec3[][] {
  const g: Vec3[][] = [];
  for (let i = 0; i <= nx; i++) {
    const row: Vec3[] = [];
    for (let j = 0; j <= ny; j++) row.push(pointAt((i / nx) * st.w, (j / ny) * st.h, st));
    g.push(row);
  }
  return g;
}

/** Single deformed point at absolute (u, v) — same deformation law as pageGrid,
 *  for slicing geometry regions (e.g. the printed plate area) consistently. */
export function pointAtU(u: number, v: number, st: PageState): Vec3 {
  return pointAt(u, v, st);
}

/** P3: hinge definition — geometry at bend 0, lift 0, lag 0 (rigid about spine). */
export function hingeRigidPoint(u: number, v: number, angle: number, h: number): Vec3 {
  return rotateAboutSpine([u, 0, v], angle);
}

/** P4: one curl strip (quad corners) i of n along u. */
export function curlStrip(i: number, n: number, st: PageState): [Vec3, Vec3, Vec3, Vec3] {
  const u0 = (i / n) * st.w, u1 = ((i + 1) / n) * st.w;
  return [pointAt(u0, 0, st), pointAt(u1, 0, st), pointAt(u1, st.h, st), pointAt(u0, st.h, st)];
}

/* ---------- P5: shadows + occlusion on the SAME geometry ---------- */
export const LIGHT: Vec3 = norm([-0.45, -1.0, -0.35]);

export function quadNormal(a: Vec3, b: Vec3, c: Vec3): Vec3 {
  return norm(cross(sub(b, a), sub(c, a)));
}

export function lambert(n: Vec3): number {
  return 0.30 + 0.70 * Math.max(0, -dot(n, LIGHT));
}

/** Shadow of a point: ray along LIGHT onto plane y = yPlane. Same math, no second pipeline. */
export function shadowOf(p: Vec3, yPlane = 0): Vec3 {
  const t = (p[1] - yPlane) / -LIGHT[1];
  return [p[0] + LIGHT[0] * t, yPlane + 0.002, p[2] + LIGHT[2] * t];
}

/** Painter's order helper: mean view depth of a point list. */
export function meanDepth(pts: Vec3[], cam: Camera): number {
  let s = 0;
  for (const p of pts) s += project(p, cam, 1, 1).depth;
  return s / pts.length;
}

/* ---------- Camera target fn (NOT a primitive — feeds P1) ---------- */
export type CamKey = { f: number; pos: Vec3; target: Vec3; fov: number; up?: Vec3 };
export function cameraAt(keys: CamKey[], frame: number): Camera {
  let a = keys[0], b = keys[keys.length - 1];
  for (let i = 0; i < keys.length - 1; i++) {
    if (frame >= keys[i].f && frame <= keys[i + 1].f) { a = keys[i]; b = keys[i + 1]; break; }
  }
  const span = Math.max(1, b.f - a.f);
  const t = Math.min(1, Math.max(0, (frame - a.f) / span));
  const e = t * t * (3 - 2 * t); // C1-at-keys easing: no jumps, velocity 0 at keys
  const mix = (x: number, y: number) => x + (y - x) * e;
  const upA = a.up ?? [0, 1, 0], upB = b.up ?? [0, 1, 0];
  const up = norm([mix(upA[0], upB[0]), mix(upA[1], upB[1]), mix(upA[2], upB[2])]);
  return {
    pos: [mix(a.pos[0], b.pos[0]), mix(a.pos[1], b.pos[1]), mix(a.pos[2], b.pos[2])],
    target: [mix(a.target[0], b.target[0]), mix(a.target[1], b.target[1]), mix(a.target[2], b.target[2])],
    fov: mix(a.fov, b.fov),
    up,
  };
}
