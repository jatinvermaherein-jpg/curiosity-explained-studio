/**
 * render-kernel.ts — ADR-0016 projection/light/camera math (D1 kernel lineage,
 * copied verbatim where marked) + a z-plane shadow for vertical parts.
 * Coordinates: x right, y up, z toward viewer. Pure + deterministic.
 */
export type Vec3 = [number, number, number];

const sub = (a: Vec3, b: Vec3): Vec3 => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const dot = (a: Vec3, b: Vec3) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const cross = (a: Vec3, b: Vec3): Vec3 => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const norm = (a: Vec3): Vec3 => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };

/* ---- P1 (verbatim from D1 motion-kernel.ts): ONE projection ---- */
export type Camera = { pos: Vec3; target: Vec3; fov: number; up?: Vec3 };
export type Projected = { x: number; y: number; depth: number };

export function project(p: Vec3, cam: Camera, vw: number, vh: number): Projected {
  const v = viewOf(p, cam);
  const f = (vh / 2) / Math.tan((cam.fov * Math.PI) / 360);
  return { x: vw / 2 + (v.vx / v.vz) * f, y: vh / 2 - (v.vy / v.vz) * f, depth: v.vz };
}

export function viewOf(p: Vec3, cam: Camera): {vx: number; vy: number; vz: number} {
  const fwd = norm(sub(cam.target, cam.pos));
  const right = norm(cross(fwd, cam.up ?? [0, 1, 0]));
  const upv = cross(right, fwd);
  const d = sub(p, cam.pos);
  return {vx: dot(d, right), vy: dot(d, upv), vz: dot(d, fwd)};
}

/* ---- P5 (verbatim): light + lambert + y-plane shadow ---- */
export const LIGHT: Vec3 = norm([-0.45, -1.0, -0.35]);

export function quadNormal(a: Vec3, b: Vec3, c: Vec3): Vec3 {
  return norm(cross(sub(b, a), sub(c, a)));
}

export function lambert(n: Vec3): number {
  return 0.30 + 0.70 * Math.max(0, -dot(n, LIGHT));
}

export function shadowOf(p: Vec3, yPlane = 0): Vec3 {
  const t = (p[1] - yPlane) / -LIGHT[1];
  return [p[0] + LIGHT[0] * t, yPlane + 0.002, p[2] + LIGHT[2] * t];
}

export function meanDepth(pts: Vec3[], cam: Camera): number {
  let s = 0;
  for (const p of pts) s += project(p, cam, 1, 1).depth;
  return s / pts.length;
}

/* ---- Camera target fn (verbatim law): C1-at-keys easing ---- */
export type CamKey = { f: number; pos: Vec3; target: Vec3; fov: number; up?: Vec3 };
export function cameraAt(keys: CamKey[], frame: number): Camera {
  let a = keys[0], b = keys[keys.length - 1];
  for (let i = 0; i < keys.length - 1; i++) {
    if (frame >= keys[i].f && frame <= keys[i + 1].f) { a = keys[i]; b = keys[i + 1]; break; }
  }
  const span = Math.max(1, b.f - a.f);
  const t = Math.min(1, Math.max(0, (frame - a.f) / span));
  const e = t * t * (3 - 2 * t);
  const mix = (x: number, y: number) => x + (y - x) * e;
  const upA = a.up ?? [0, 1, 0], upB = b.up ?? [0, 1, 0];
  const up = norm([mix(upA[0], upB[0]), mix(upA[1], upB[1]), mix(upA[2], upB[2])]);
  return {
    pos: [mix(a.pos[0], b.pos[0]), mix(a.pos[1], b.pos[1]), mix(a.pos[2], b.pos[2])] as Vec3,
    target: [mix(a.target[0], b.target[0]), mix(a.target[1], b.target[1]), mix(a.target[2], b.target[2])] as Vec3,
    fov: mix(a.fov, b.fov),
    up,
  };
}
