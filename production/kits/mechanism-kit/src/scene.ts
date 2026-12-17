/**
 * scene.ts — D2 MECHANICAL SYSTEM compositor (rev-2 CINEMATIC).
 * Victorian brass-and-mahogany mechanism on a field-journal page.
 *
 * rev-2 visual system: cast shadows on the plate (light up-right-front per
 * D1 LIGHT law), brushed-brass + wood-grain materials, rim highlights,
 * depth-of-field on the page, light pool, film grain, split-tone grade.
 * LAWS unchanged: every animated quantity = pure fn of θ(t); deterministic
 * (no Date/Math.random — fixed LCG for the grain tile); painter order explicit.
 */
import {gearAngle, gearTeeth, crankSliderPos, linkAngle, dialNeedle} from './kernel/mech-kernel';
import {project, cameraAt, shadowOf, LIGHT, CamKey, Camera, Vec3} from './kernel/render-kernel';

export const W = 1080, H = 1920, DURATION = 450, FPS = 30;

/* ================= MASTER CRANK θ(t) ================= */
const sstep = (x: number) => { const t = Math.min(1, Math.max(0, x)); return t * t * (3 - 2 * t); };
function speedAt(f: number): number {
  if (f < 60) return 0.008;
  if (f < 150) return 0.008 + (0.06 - 0.008) * sstep((f - 60) / 90);
  if (f < 300) return 0.06;
  if (f < 400) return 0.06 + (0.012 - 0.06) * sstep((f - 300) / 100);
  return 0.012;
}
export const THETA: number[] = (() => {
  const t = [0.35];
  for (let f = 1; f <= DURATION; f++) t.push(t[f - 1] + speedAt(f - 0.5));
  return t;
})();
export const thetaAt = (f: number): number => THETA[Math.min(DURATION, Math.max(0, Math.round(f)))];

/* ================= GEOMETRY CONSTANTS ================= */
const M = 0.024;
const G1 = {N: 24, c: [-0.55, 1.18] as [number, number]};
const MU12 = (-25 * Math.PI) / 180, MU23 = (35 * Math.PI) / 180, MU34 = (-50 * Math.PI) / 180;
const ctr = (a: [number, number], mu: number, d: number): [number, number] =>
  [a[0] + d * Math.cos(mu), a[1] + d * Math.sin(mu)];
const G2 = {N: 16, c: ctr(G1.c, MU12, ((24 + 16) * M) / 2)};
const G3 = {N: 32, c: ctr(G2.c, MU23, ((16 + 32) * M) / 2)};
const G4 = {N: 12, c: ctr(G3.c, MU34, ((32 + 12) * M) / 2)};
function meshA(mu: number, Ni: number, Nj: number, si: number, Ai: number) {
  const sj = -(Ni / Nj) * si;
  const Aj = mu + Math.PI + Math.PI / Nj - (sj * (mu - Ai)) / si;
  return {sj, Aj, phi: Aj + (Ni / Nj) * Ai};
}
const PH2 = meshA(MU12, 24, 16, 1, 0);
const PH3 = meshA(MU23, 16, 32, PH2.sj, PH2.Aj);
const PH4 = meshA(MU34, 32, 12, PH3.sj, PH3.Aj);

const CRANK_R = 0.16, ROD_L = 0.55;
const FLY = {c: [-0.55, 0.66] as [number, number], r: 0.28};
const PULLEY = {c: [0.18, 0.62] as [number, number], r: 0.10};
const DIAL = {c: [0.62, 0.35] as [number, number], rFace: 0.26, rBezel: 0.29};
const LEVER = {pivot: [0.10, 0.34] as [number, number], len: 0.30};
const LINK_PIN = [0.46, 0.44] as [number, number];
const NEEDLE_PHASE = -Math.PI / 2 + 0.6;
const PLATE_Z = 0.065;               // plate front face — shadow catcher

/* ================= PART POSES (coupling registry — unchanged law) ================= */
export type PoseFn = (th: number) => number;
export const PARTS_REGISTER: {id: string; name: string; pose: PoseFn}[] = [
  {id: '01', name: 'gear drive (N24)',     pose: (th) => th},
  {id: '02', name: 'gear 2 (N16)',         pose: (th) => gearAngle(th, 24 / 16, PH2.phi)},
  {id: '03', name: 'gear 3 (N32)',         pose: (th) => gearAngle(gearAngle(th, 24 / 16, PH2.phi), 16 / 32, PH3.phi)},
  {id: '04', name: 'gear 4 (N12)',         pose: (th) => gearAngle(gearAngle(gearAngle(th, 24 / 16, PH2.phi), 16 / 32, PH3.phi), 32 / 12, PH4.phi)},
  {id: '05', name: 'crank wheel',          pose: (th) => th},
  {id: '06', name: 'connecting rod',       pose: (th) => Math.PI - crankSliderPos(th + Math.PI, CRANK_R, ROD_L).rodAngle}, // ADR-0028: world pin→piston angle = π − kernel angle at θ+π (mirrored slider)
  {id: '07', name: 'piston',               pose: (th) => crankSliderPos(th, CRANK_R, ROD_L).x},
  {id: '08', name: 'flywheel',             pose: (th) => th},
  {id: '09', name: 'lever',                pose: (th) => leverAngle(th)},
  {id: '10', name: 'link A',               pose: (th) => linksOf(th).angle},
  {id: '11', name: 'link B (elbow x)',      pose: (th) => linksOf(th).points[1].x},
  {id: '12', name: 'dial face (static)',   pose: () => 0},
  {id: '13', name: 'dial needle',          pose: (th) => needleAngle(th)},
  {id: '14', name: 'governor belt wheel',  pose: (th) => gearAngle(th, 0.6, 0.77)},
  {id: '15', name: 'escapement anchor',    pose: (th) => linkAngle({x: G4.c[0], y: G4.c[1], angle: gearAngle(gearAngle(gearAngle(th, 24 / 16, PH2.phi), 16 / 32, PH3.phi), 32 / 12, PH4.phi) * 1.1}, [0.16]).angle},
];
// ADR-0028 fix 2026-12-17: piston mirrors left (G1.c − x) while the pin sits at θ — the kernel must be
// evaluated at θ+π so the slider lands on the pin's mirrored side; rod length is then exactly ROD_L
// (was varying 0.23…0.87). Convention per src/tests/scene-gearcrank.ts header.
function pistonX(th: number) { return G1.c[0] - crankSliderPos(th + Math.PI, CRANK_R, ROD_L).x; }
function pinAt(th: number): [number, number] { return [G1.c[0] + CRANK_R * Math.cos(th), G1.c[1] + CRANK_R * Math.sin(th)]; }
function leverAngle(th: number): number {
  return linkAngle({x: LEVER.pivot[0], y: LEVER.pivot[1], target: {x: pistonX(th), y: 1.02}}, [LEVER.len]).angle;
}
const LINK_L1 = 0.375, LINK_L2 = 0.285;  // F1 fix 2026-12-16: span d(tip→pin) ∈ [0.6145, 0.6293]; elbow side B (clears pivot/pulley/bezel)
function linksOf(th: number) {
  const a = leverAngle(th);
  const tip = {x: LEVER.pivot[0] + Math.cos(a) * LEVER.len, y: LEVER.pivot[1] + Math.sin(a) * LEVER.len};
  const dx = LINK_PIN[0] - tip.x, dy = LINK_PIN[1] - tip.y;
  const d = Math.hypot(dx, dy);
  const pa = (d * d + LINK_L1 * LINK_L1 - LINK_L2 * LINK_L2) / (2 * d);
  const ph = Math.sqrt(Math.max(0, LINK_L1 * LINK_L1 - pa * pa));
  const ux = dx / d, uy = dy / d;
  const elbow = {x: tip.x + ux * pa + uy * ph, y: tip.y + uy * pa - ux * ph};
  return {
    angle: Math.atan2(elbow.y - tip.y, elbow.x - tip.x),
    points: [tip, elbow, {x: LINK_PIN[0], y: LINK_PIN[1]}],
    end: {x: LINK_PIN[0], y: LINK_PIN[1]},
  };
}
const LEVER_REF = leverAngle(THETA[225]);
/* F2+F3 fix 2026-12-16: needle is driven by the lever/link chain (narrated cause),
 * bounded swing ≈ 55° — a gauge reading, not a spinner. Registry + draw share this. */
function needleAngle(th: number): number {
  return dialNeedle(leverAngle(th) - LEVER_REF, 8.3);
}

/* ================= CAMERA (unchanged beats) ================= */
export const CAM_KEYS: CamKey[] = [
  {f: 0,   pos: [0.35, 1.62, 6.60], target: [-0.15, 0.92, 0.06], fov: 42},
  {f: 60,  pos: [0.10, 1.55, 6.25], target: [-0.16, 0.95, 0.06], fov: 41.8},
  {f: 150, pos: [-1.20, 1.42, 6.20], target: [-0.18, 1.00, 0.06], fov: 41.5},
  {f: 225, pos: [-3.10, 1.45, 5.20], target: [-0.25, 0.98, 0.06], fov: 41.5},
  {f: 300, pos: [-2.40, 1.30, 2.60], target: [-1.05, 1.18, 0.06], fov: 37},
  {f: 370, pos: [0.85, 0.85, 2.10], target: [0.62, 0.35, 0.13], fov: 36},
  {f: 450, pos: [1.00, 0.80, 1.95], target: [0.62, 0.34, 0.13], fov: 35.5},
];

/* ================= CINEMATIC MATERIAL SYSTEM ================= */
type Ctx = CanvasRenderingContext2D;

/* deterministic grain tile (fixed LCG — no Math.random) */
const GRAIN = (() => {
  const n = 128, c = new Uint8ClampedArray(n * n);
  let s = 20261215;
  for (let i = 0; i < n * n; i++) { s = (s * 1664525 + 1013904223) >>> 0; c[i] = 32 + (s % 160); }
  return {n, c};
})();
function grainPattern(ctx: Ctx): CanvasPattern | null {
  if (!(ctx as any).__grain) {
    const img = ctx.createImageData(GRAIN.n, GRAIN.n);
    for (let i = 0; i < GRAIN.n * GRAIN.n; i++) {
      img.data[i * 4] = GRAIN.c[i]; img.data[i * 4 + 1] = GRAIN.c[i]; img.data[i * 4 + 2] = GRAIN.c[i];
      img.data[i * 4 + 3] = 255;
    }
    const oc = document.createElement('canvas'); oc.width = GRAIN.n; oc.height = GRAIN.n;
    oc.getContext('2d')!.putImageData(img, 0, 0);
    (ctx as any).__grain = ctx.createPattern(oc, 'repeat');
  }
  return (ctx as any).__grain;
}

function poly(ctx: Ctx, pts: Vec3[], cam: Camera, fill: string | CanvasGradient, stroke?: string, lw = 2) {
  ctx.beginPath();
  for (let i = 0; i < pts.length; i++) {
    const p = project(pts[i], cam, W, H);
    if (i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y);
  }
  ctx.closePath();
  ctx.fillStyle = fill; ctx.fill();
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
}

/* shadow of a world point onto the PLATE face (light up-right-front → shadow down-left) */
function shadowOnZ(p: Vec3, zPlane: number): Vec3 {
  const t = (zPlane - p[2]) / LIGHT[2];
  return [p[0] + LIGHT[0] * t, p[1] + LIGHT[1] * t, zPlane - 0.0005];
}

function polyShadowZ(ctx: Ctx, pts: Vec3[], cam: Camera, zPlane: number, alpha = 0.22) {
  poly(ctx, pts.map((p) => shadowOnZ(p, zPlane)), cam, `rgba(25,15,8,${alpha})`);
}

function circlePts(cx: number, cy: number, z: number, r: number, n = 40, a0 = 0): Vec3[] {
  const pts: Vec3[] = [];
  for (let i = 0; i < n; i++) {
    const a = a0 + (i / n) * Math.PI * 2;
    pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r, z]);
  }
  return pts;
}

function circle(ctx: Ctx, cam: Camera, cx: number, cy: number, z: number, r: number, fill: string | CanvasGradient, stroke?: string, lw = 2) {
  poly(ctx, circlePts(cx, cy, z, r), cam, fill, stroke, lw);
}

function screenOf(cam: Camera, p: Vec3) { return project(p, cam, W, H); }

function brassGrad(ctx: Ctx, cx: number, cy: number, rPx: number): CanvasGradient {
  const g = ctx.createRadialGradient(cx - rPx * 0.35, cy - rPx * 0.4, rPx * 0.12, cx, cy, Math.abs(rPx) * 1.18);
  g.addColorStop(0, '#F4DE9A'); g.addColorStop(0.35, '#DDBC5E'); g.addColorStop(0.7, '#B08D3E'); g.addColorStop(1, '#7A5A22');
  return g;
}
function ironGrad(ctx: Ctx, cx: number, cy: number, rPx: number): CanvasGradient {
  const g = ctx.createLinearGradient(cx - rPx, cy - rPx, cx + rPx, cy + rPx);
  g.addColorStop(0, '#9A9A9A'); g.addColorStop(0.45, '#6E6E6E'); g.addColorStop(1, '#3E3E3E');
  return g;
}
function woodGrad(ctx: Ctx, x0: number, y0: number, x1: number, y1: number): CanvasGradient {
  const g = ctx.createLinearGradient(x0, y0, x1, y1);
  g.addColorStop(0, '#8A5A32'); g.addColorStop(0.45, '#6B4226'); g.addColorStop(1, '#3F2412');
  return g;
}

/* rim light arc: bright top-left arc along a circle (light up-right-front per LIGHT law → highlight up-left on faces) */
function rimArc(ctx: Ctx, cam: Camera, cx: number, cy: number, z: number, r: number, alpha: number, lw: number) {
  const a0 = Math.PI * 0.85, a1 = Math.PI * 1.65;
  ctx.beginPath();
  for (let i = 0; i <= 24; i++) {
    const a = a0 + ((a1 - a0) * i) / 24;
    const p = project([cx + Math.cos(a) * r, cy + Math.sin(a) * r, z], cam, W, H);
    if (i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y);
  }
  ctx.strokeStyle = `rgba(255,242,205,${alpha})`;
  ctx.lineWidth = lw;
  ctx.stroke();
}

function drawGear(ctx: Ctx, cam: Camera, N: number, angle: number, cx: number, cy: number, z: number) {
  const prof = gearTeeth(N, M);
  const gearPts = (zz: number, dx = 0, dy = 0) =>
    prof.points.map((p) => {
      const c = Math.cos(angle), s = Math.sin(angle);
      return [cx + dx + p.x * c - p.y * s, cy + dy + p.x * s + p.y * c, zz] as Vec3;
    });
  // extrusion (side wall, opposite-light offset)
  poly(ctx, gearPts(z - 0.021, 0.013, 0.009), cam, '#5B4218', '#2E2109', 1.5);
  const c2 = screenOf(cam, [cx, cy, z]);
  const rPx = Math.abs(screenOf(cam, [cx + prof.outerR, cy, z]).x - c2.x) || 40;
  // face
  poly(ctx, gearPts(z), cam, brassGrad(ctx, c2.x, c2.y, rPx), '#2E2109', 2.2);
  // brushed radial texture (deterministic spokes-of-grain)
  ctx.save();
  ctx.globalAlpha = 0.10;
  for (let k = 0; k < 36; k++) {
    const a = angle * 1 + (k * Math.PI * 2) / 36;
    const p1 = screenOf(cam, [cx + Math.cos(a) * prof.rootR * 0.32, cy + Math.sin(a) * prof.rootR * 0.32, z + 0.001]);
    const p2 = screenOf(cam, [cx + Math.cos(a) * prof.outerR * 0.96, cy + Math.sin(a) * prof.outerR * 0.96, z + 0.001]);
    ctx.beginPath(); ctx.moveTo(p1.x, p1.y); ctx.lineTo(p2.x, p2.y);
    ctx.strokeStyle = k % 2 ? '#FFF3C4' : '#3A2C12'; ctx.lineWidth = 1.6; ctx.stroke();
  }
  ctx.restore();
  // chamfer ring + dark rim shadow + bright arc
  circle(ctx, cam, cx, cy, z + 0.0015, prof.rootR * 0.97, 'rgba(0,0,0,0)', 'rgba(46,33,9,0.35)', 3);
  rimArc(ctx, cam, cx, cy, z + 0.002, prof.outerR * 0.90, 0.5, Math.max(3, rPx * 0.10));
  // spokes
  const rr = prof.rootR * 0.92;
  for (let k = 0; k < 4; k++) {
    const a = angle + (k * Math.PI) / 2 + Math.PI / 4;
    poly(ctx, [
      [cx + Math.cos(a - 0.16) * prof.rootR * 0.30, cy + Math.sin(a - 0.16) * prof.rootR * 0.30, z + 0.002],
      [cx + Math.cos(a + 0.16) * prof.rootR * 0.30, cy + Math.sin(a + 0.16) * prof.rootR * 0.30, z + 0.002],
      [cx + Math.cos(a + 0.10) * rr, cy + Math.sin(a + 0.10) * rr, z + 0.002],
      [cx + Math.cos(a - 0.10) * rr, cy + Math.sin(a - 0.10) * rr, z + 0.002],
    ], cam, '#A8862E', '#6E5426', 1.5);
  }
  // hub: layered rings + bolts
  circle(ctx, cam, cx, cy, z + 0.003, prof.rootR * 0.30, brassGrad(ctx, c2.x, c2.y, rPx * 0.35), '#2E2109', 2);
  for (let k = 0; k < 3; k++) {
    const a = angle * 1.0 + (k * Math.PI * 2) / 3;
    circle(ctx, cam, cx + Math.cos(a) * prof.rootR * 0.19, cy + Math.sin(a) * prof.rootR * 0.19, z + 0.004, prof.rootR * 0.045, '#3A2C12');
    circle(ctx, cam, cx + Math.cos(a) * prof.rootR * 0.19 - 0.004, cy + Math.sin(a) * prof.rootR * 0.19 + 0.004, z + 0.005, prof.rootR * 0.016, 'rgba(255,242,205,0.5)');
  }
  circle(ctx, cam, cx, cy, z + 0.006, prof.rootR * 0.115, '#241A08');
  circle(ctx, cam, cx - 0.008, cy + 0.008, z + 0.007, prof.rootR * 0.035, 'rgba(255,242,205,0.45)');
}

function drawBox(ctx: Ctx, cam: Camera, x0: number, x1: number, y0: number, y1: number, z0: number, z1: number, frontG: CanvasGradient | string, side: string, top: string) {
  poly(ctx, [[x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0]], cam, side);
  poly(ctx, [[x1, y0, z0], [x1, y0, z1], [x1, y1, z1], [x1, y1, z0]], cam, side);
  poly(ctx, [[x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0]], cam, top);
  poly(ctx, [[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], cam, frontG, '#241A0E', 2.2);
  // top-edge highlight + bottom edge dark
  poly(ctx, [[x0, y1 - 0.006, z1 + 0.001], [x1, y1 - 0.006, z1 + 0.001], [x1, y1, z1 + 0.001], [x0, y1, z1 + 0.001]], cam, 'rgba(255,238,200,0.18)');
}

function bar(ctx: Ctx, cam: Camera, ax: number, ay: number, bx: number, by: number, w: number, z: number, fill: string | CanvasGradient, stroke = '#241A0E') {
  const dx = bx - ax, dy = by - ay, l = Math.hypot(dx, dy) || 1;
  const px = (-dy / l) * w, py = (dx / l) * w;
  poly(ctx, [[ax + px, ay + py, z], [bx + px, by + py, z], [bx - px, by - py, z], [ax - px, ay - py, z]], cam, fill, stroke, 1.8);
  // highlight stripe along the top edge
  poly(ctx, [[ax + px * 0.55, ay + py * 0.55 + 0.004, z + 0.001], [bx + px * 0.55, by + py * 0.55 + 0.004, z + 0.001],
             [bx + px * 0.15, by + py * 0.15 + 0.004, z + 0.001], [ax + px * 0.15, ay + py * 0.15 + 0.004, z + 0.001]],
    cam, 'rgba(255,242,205,0.16)');
}

function shadowPoly(ctx: Ctx, cam: Camera, pts: Vec3[], alpha = 0.13) {
  poly(ctx, pts.map((p) => shadowOf(p, 0)), cam, `rgba(48,43,38,${alpha})`);
}

/* ================= drawScene (rev-2) ================= */
export function drawScene(ctx: Ctx, frame: number) {
  const cam = cameraAt(CAM_KEYS, frame);
  const th = thetaAt(frame);
  const th2 = gearAngle(th, 24 / 16, PH2.phi);
  const th3 = gearAngle(th2, 16 / 32, PH3.phi);
  const th4 = gearAngle(th3, 32 / 12, PH4.phi);
  const thBelt = gearAngle(th, 0.6, 0.77);

  // ---- page (slight DOF blur) ----
  ctx.save();
  ctx.filter = 'blur(2.2px)';
  const pageG = ctx.createLinearGradient(0, 0, 0, H);
  pageG.addColorStop(0, '#F8F0DE'); pageG.addColorStop(0.5, '#F2E6CD'); pageG.addColorStop(1, '#DFCDA8');
  poly(ctx, [[-3.2, 0, -2.6], [3.2, 0, -2.6], [3.2, 0, 3.0], [-3.2, 0, 3.0]], cam, pageG);
  for (let z = -1.6; z <= 2.4; z += 0.34) {
    poly(ctx, [[-2.8, 0.001, z], [2.8, 0.001, z], [2.8, 0.001, z + 0.012], [-2.8, 0.001, z + 0.012]], cam, 'rgba(48,43,38,0.05)');
  }
  poly(ctx, [[-2.15, 0.002, -1.75], [2.15, 0.002, -1.75], [2.15, 0.002, -1.71], [-2.15, 0.002, -1.71]], cam, 'rgba(48,43,38,0.30)');
  poly(ctx, [[-2.15, 0.002, 2.35], [2.15, 0.002, 2.35], [2.15, 0.002, 2.39], [-2.15, 0.002, 2.39]], cam, 'rgba(48,43,38,0.30)');
  poly(ctx, [[-2.15, 0.002, -1.75], [-2.11, 0.002, -1.75], [-2.11, 0.002, 2.39], [-2.15, 0.002, 2.39]], cam, 'rgba(48,43,38,0.30)');
  poly(ctx, [[2.11, 0.002, -1.75], [2.15, 0.002, -1.75], [2.15, 0.002, 2.39], [2.11, 0.002, 2.39]], cam, 'rgba(48,43,38,0.30)');
  ctx.restore();

  // ---- warm light pool on the page ----
  {
    const lp = screenOf(cam, [-0.2, 0, 1.0]);
    const g = ctx.createRadialGradient(lp.x, lp.y, 40, lp.x, lp.y, H * 0.75);
    g.addColorStop(0, 'rgba(255,238,205,0.22)'); g.addColorStop(1, 'rgba(255,238,205,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  }

  // ---- page shadows of the whole assembly ----
  shadowPoly(ctx, cam, [[-1.55, 0, -0.28], [1.25, 0, -0.28], [1.25, 0.10, 0.28], [-1.55, 0.10, 0.28], [-1.55, 0, 0.28]], 0.17);
  shadowPoly(ctx, cam, [[-1.45, 0.10, 0.02], [1.15, 0.10, 0.02], [1.15, 1.72, 0.065], [-1.45, 1.72, 0.065]], 0.16);

  // ---- plinth + backplate (grained mahogany) ----
  drawBox(ctx, cam, -1.55, 1.25, 0, 0.10, -0.28, 0.28, woodGrad(ctx, W * 0.2, H * 0.8, W * 0.8, H * 0.2), '#2E1A0C', '#5C3A21');
  drawBox(ctx, cam, -1.45, 1.15, 0.10, 1.72, 0.02, PLATE_Z, woodGrad(ctx, W * 0.15, H * 0.15, W * 0.85, H * 0.75), '#33200F', '#7A4E2D');
  // wood grain streaks on the plate face
  ctx.save();
  for (let i = 0; i < 16; i++) {
    const y = 0.18 + i * 0.098;
    const p1 = screenOf(cam, [-1.42, y, PLATE_Z + 0.001]);
    const p2 = screenOf(cam, [1.12, y + 0.012 * Math.sin(i * 2.7), PLATE_Z + 0.001]);
    ctx.beginPath(); ctx.moveTo(p1.x, p1.y); ctx.lineTo(p2.x, p2.y);
    ctx.strokeStyle = i % 3 ? 'rgba(30,16,6,0.10)' : 'rgba(255,220,170,0.07)';
    ctx.lineWidth = 2 + (i % 4); ctx.stroke();
  }
  ctx.restore();
  // plate top-edge light + global light gradient on plate
  {
    const lp = screenOf(cam, [-1.3, 1.68, PLATE_Z]);
    const g = ctx.createRadialGradient(lp.x, lp.y, 30, lp.x, lp.y, H * 0.8);
    g.addColorStop(0, 'rgba(255,236,195,0.13)'); g.addColorStop(1, 'rgba(20,10,4,0.16)');
    ctx.save(); ctx.beginPath();
    const f = [[-1.45, 0.10, PLATE_Z], [1.15, 0.10, PLATE_Z], [1.15, 1.72, PLATE_Z], [-1.45, 1.72, PLATE_Z]];
    f.forEach((p, i) => { const q = screenOf(cam, p); i ? ctx.lineTo(q.x, q.y) : ctx.moveTo(q.x, q.y); });
    ctx.closePath(); ctx.clip(); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  }
  // corner studs (brass with slot + highlight)
  for (const [sx, sy] of [[-1.36, 0.24], [1.06, 0.24], [-1.36, 1.58], [1.06, 1.58]] as [number, number][]) {
    const s2 = screenOf(cam, [sx, sy, 0.068]);
    circle(ctx, cam, sx, sy, 0.068, 0.038, brassGrad(ctx, s2.x, s2.y, 30), '#2E2109', 2);
    bar(ctx, cam, sx - 0.020, sy + 0.008, sx + 0.020, sy - 0.008, 0.004, 0.070, 'rgba(46,33,9,0.8)');
    circle(ctx, cam, sx - 0.010, sy + 0.010, 0.071, 0.010, 'rgba(255,242,205,0.55)');
  }

  // ---- CAST SHADOWS ON THE PLATE (light up-right-front → down-left) ----
  const gearShadow = (N: number, angle: number, cx: number, cy: number, z: number, r: number) => {
    const prof = gearTeeth(N, M);
    const pts = prof.points.map((p) => {
      const c = Math.cos(angle), s = Math.sin(angle);
      return [cx + p.x * c - p.y * s, cy + p.x * s + p.y * c, z] as Vec3;
    });
    polyShadowZ(ctx, pts, cam, PLATE_Z, 0.22);
    polyShadowZ(ctx, circlePts(cx, cy, z, r * 1.06), cam, PLATE_Z, 0.10);
  };
  gearShadow(G1.N, th, G1.c[0], G1.c[1], 0.095, 0.31);
  gearShadow(G2.N, th2, G2.c[0], G2.c[1], 0.10, 0.21);
  gearShadow(G3.N, th3, G3.c[0], G3.c[1], 0.105, 0.41);
  gearShadow(G4.N, th4, G4.c[0], G4.c[1], 0.11, 0.17);
  polyShadowZ(ctx, circlePts(FLY.c[0], FLY.c[1], 0.095, FLY.r), cam, PLATE_Z, 0.20);
  polyShadowZ(ctx, circlePts(DIAL.c[0], DIAL.c[1], 0.13, DIAL.rBezel), cam, PLATE_Z, 0.22);
  polyShadowZ(ctx, [[-1.34, 1.04, 0.115], [-0.84, 1.04, 0.115], [-0.84, 1.32, 0.115], [-1.34, 1.32, 0.115]], cam, PLATE_Z, 0.20);
  {
    const pin = pinAt(th), px = pistonX(th);
    polyShadowZ(ctx, [[px - 0.055, 1.085, 0.13], [px + 0.055, 1.085, 0.13], [px + 0.055, 1.275, 0.13], [px - 0.055, 1.275, 0.13]], cam, PLATE_Z, 0.16);
    polyShadowZ(ctx, [[pin[0] - 0.03, pin[1] - 0.03, 0.13], [px + 0.03, (1.085 + 1.275) / 2 - 0.03, 0.13], [px + 0.03, (1.085 + 1.275) / 2 + 0.03, 0.13], [pin[0] + 0.03, pin[1] + 0.03, 0.13]], cam, PLATE_Z, 0.12);
  }

  // ---- shafts ----
  for (const g of [G2, G3, G4]) bar(ctx, cam, g.c[0], g.c[1] - 0.10, g.c[0], g.c[1] + 0.10, 0.015, 0.085, ironGrad(ctx, W / 2, H / 2, 80));
  bar(ctx, cam, G1.c[0], 0.38, G1.c[0], 1.30, 0.018, 0.085, ironGrad(ctx, W / 2, H / 2, 80));

  // ---- belt (leather) ----
  {
    const [x1, y1] = FLY.c, [x2, y2] = PULLEY.c;
    const d = Math.hypot(x2 - x1, y2 - y1);
    const a = Math.atan2(y2 - y1, x2 - x1), b = Math.acos((FLY.r - PULLEY.r) / d);
    for (const s of [1, -1]) {
      const t1 = a + s * b;
      bar(ctx, cam, x1 + Math.cos(t1) * FLY.r, y1 + Math.sin(t1) * FLY.r, x2 + Math.cos(t1) * PULLEY.r, y2 + Math.sin(t1) * PULLEY.r, 0.013, 0.078, '#4A3520', '#221408');
    }
  }

  // ---- flywheel (smooth heavy rim) ----
  {
    const f2 = screenOf(cam, [FLY.c[0], FLY.c[1], 0.095]);
    circle(ctx, cam, FLY.c[0] + 0.012, FLY.c[1] + 0.008, 0.084, FLY.r, '#4E3814');
    circle(ctx, cam, FLY.c[0], FLY.c[1], 0.095, FLY.r, brassGrad(ctx, f2.x, f2.y, 260), '#2E2109', 2.5);
    rimArc(ctx, cam, FLY.c[0], FLY.c[1], 0.097, FLY.r * 0.93, 0.42, 6);
    for (let k = 0; k < 4; k++) {
      const a = th + (k * Math.PI) / 2;
      bar(ctx, cam, FLY.c[0] + Math.cos(a) * FLY.r * 0.22, FLY.c[1] + Math.sin(a) * FLY.r * 0.22,
        FLY.c[0] + Math.cos(a) * FLY.r * 0.86, FLY.c[1] + Math.sin(a) * FLY.r * 0.86, 0.030, 0.097, '#A8862E', '#5B4218');
    }
    circle(ctx, cam, FLY.c[0], FLY.c[1], 0.098, FLY.r * 0.62, brassGrad(ctx, f2.x, f2.y, 160), '#2E2109', 2);
    circle(ctx, cam, FLY.c[0], FLY.c[1], 0.100, FLY.r * 0.20, '#241A08');
    circle(ctx, cam, FLY.c[0] - 0.01, FLY.c[1] + 0.01, 0.101, FLY.r * 0.06, 'rgba(255,242,205,0.4)');
    drawGear(ctx, cam, 12, thBelt, PULLEY.c[0], PULLEY.c[1], 0.10);
  }

  // ---- gear train ----
  drawGear(ctx, cam, G1.N, th, G1.c[0], G1.c[1], 0.095);
  drawGear(ctx, cam, G2.N, th2, G2.c[0], G2.c[1], 0.10);
  drawGear(ctx, cam, G3.N, th3, G3.c[0], G3.c[1], 0.105);
  drawGear(ctx, cam, G4.N, th4, G4.c[0], G4.c[1], 0.11);

  // ---- escapement anchor ----
  {
    const esc = linkAngle({x: G4.c[0], y: G4.c[1], angle: th4 * 1.1}, [0.16]);
    bar(ctx, cam, G4.c[0], G4.c[1], esc.end.x, esc.end.y, 0.015, 0.112, ironGrad(ctx, W / 2, H / 2, 60));
    const e2 = screenOf(cam, [esc.end.x, esc.end.y, 0.114]);
    circle(ctx, cam, esc.end.x, esc.end.y, 0.114, 0.030, brassGrad(ctx, e2.x, e2.y, 24), '#2E2109', 1.8);
  }

  // ---- crank disc + pin + cylinder + piston + rod ----
  {
    const pin = pinAt(th), px = pistonX(th);
    const c2 = screenOf(cam, [G1.c[0], G1.c[1], 0.105]);
    circle(ctx, cam, G1.c[0], G1.c[1], 0.105, 0.20, brassGrad(ctx, c2.x, c2.y, 180), '#2E2109', 2.2);
    rimArc(ctx, cam, G1.c[0], G1.c[1], 0.107, 0.185, 0.4, 5);
    circle(ctx, cam, pin[0], pin[1], 0.108, 0.032, brassGrad(ctx, c2.x + 40, c2.y - 30, 30), '#2E2109', 1.8);
    // cylinder
    const cylG = ctx.createLinearGradient(0, H * 0.3, 0, H * 0.36);
    cylG.addColorStop(0, '#8E8E8E'); cylG.addColorStop(0.35, '#616161'); cylG.addColorStop(1, '#383838');
    drawBox(ctx, cam, -1.34, -0.84, 1.04, 1.32, 0.10, 0.115, cylG, '#2C2C2C', '#7A7A7A');
    for (const by of [1.085, 1.275]) bar(ctx, cam, -1.325, by, -0.855, by, 0.006, 0.116, 'rgba(255,242,205,0.14)');
    // piston head + rod
    const pisG = ctx.createLinearGradient(0, H * 0.32, 0, H * 0.37);
    pisG.addColorStop(0, '#A9A9A9'); pisG.addColorStop(0.4, '#7A7A7A'); pisG.addColorStop(1, '#4A4A4A');
    drawBox(ctx, cam, px - 0.055, px + 0.055, 1.085, 1.275, 0.115, 0.13, pisG, '#3E3E3E', '#B5B5B5');
    const rodG = ctx.createLinearGradient(0, 0, W, 0);
    rodG.addColorStop(0, '#9A9A9A'); rodG.addColorStop(0.5, '#707070'); rodG.addColorStop(1, '#4E4E4E');
    bar(ctx, cam, pin[0], pin[1], px, (1.085 + 1.275) / 2, 0.021, 0.128, rodG, '#232323');
    circle(ctx, cam, px, (1.085 + 1.275) / 2, 0.130, 0.024, '#8A8A8A', '#232323', 1.6);
    circle(ctx, cam, pin[0], pin[1], 0.131, 0.020, '#8A8A8A', '#232323', 1.6);
  }

  // ---- dial (rich) ----
  {
    const d2 = screenOf(cam, [DIAL.c[0], DIAL.c[1], 0.13]);
    // bezel
    circle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.13, DIAL.rBezel, brassGrad(ctx, d2.x, d2.y, 230), '#2E2109', 2.5);
    rimArc(ctx, cam, DIAL.c[0], DIAL.c[1], 0.131, DIAL.rBezel * 0.94, 0.55, 7);
    // face: warm ivory with depth
    const faceG = ctx.createRadialGradient(d2.x - 30, d2.y - 36, 20, d2.x, d2.y, 230);
    faceG.addColorStop(0, '#FBF4E2'); faceG.addColorStop(0.75, '#EFE3C4'); faceG.addColorStop(1, '#D8C69E');
    circle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.132, DIAL.rFace, faceG, '#5B4A28', 2);
    // inner shadow ring
    circle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.133, DIAL.rFace * 0.94, 'rgba(0,0,0,0)', 'rgba(90,70,40,0.30)', 6);
    // 60 ticks (5th larger)
    for (let k = 0; k < 60; k++) {
      const a = (k / 60) * Math.PI * 2 + NEEDLE_PHASE;
      const big = k % 5 === 0;
      bar(ctx, cam,
        DIAL.c[0] + Math.cos(a) * DIAL.rFace * (big ? 0.74 : 0.86), DIAL.c[1] + Math.sin(a) * DIAL.rFace * (big ? 0.74 : 0.86),
        DIAL.c[0] + Math.cos(a) * DIAL.rFace * 0.97, DIAL.c[1] + Math.sin(a) * DIAL.rFace * 0.97,
        big ? 0.010 : 0.005, 0.134, '#302B26');
    }
    const nA = needleAngle(th) + NEEDLE_PHASE;
    // needle shadow on face + needle + counterweight + hub
    bar(ctx, cam,
      DIAL.c[0] - Math.cos(nA) * DIAL.rFace * 0.16 + 0.012, DIAL.c[1] - Math.sin(nA) * DIAL.rFace * 0.16 - 0.012,
      DIAL.c[0] + Math.cos(nA) * DIAL.rFace * 0.78 + 0.012, DIAL.c[1] + Math.sin(nA) * DIAL.rFace * 0.78 - 0.012,
      0.012, 0.146, 'rgba(60,40,20,0.28)');
    const nG = ctx.createLinearGradient(d2.x - 60, d2.y - 60, d2.x + 60, d2.y + 60);
    nG.addColorStop(0, '#C9523F'); nG.addColorStop(1, '#8E2C1D');
    bar(ctx, cam,
      DIAL.c[0] - Math.cos(nA) * DIAL.rFace * 0.18, DIAL.c[1] - Math.sin(nA) * DIAL.rFace * 0.18,
      DIAL.c[0] + Math.cos(nA) * DIAL.rFace * 0.80, DIAL.c[1] + Math.sin(nA) * DIAL.rFace * 0.80,
      0.013, 0.15, nG, '#4E1710');
    circle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.152, 0.032, '#2B2118', '#120C06', 1.6);
    circle(ctx, cam, DIAL.c[0] - 0.008, DIAL.c[1] + 0.008, 0.153, 0.011, 'rgba(255,242,205,0.45)');
  }

  // ---- lever + links (drawn after the dial so the chain + drive stud read over the face; z 0.14 > face 0.13 = z-consistent) ----
  {
    const lA = leverAngle(th);
    const tip = {x: LEVER.pivot[0] + Math.cos(lA) * LEVER.len, y: LEVER.pivot[1] + Math.sin(lA) * LEVER.len};
    const links = linksOf(th);
    bar(ctx, cam, LEVER.pivot[0], LEVER.pivot[1], tip.x, tip.y, 0.023, 0.14, brassGrad(ctx, W * 0.55, H * 0.86, 200), '#2E2109');
    const p2 = screenOf(cam, [LEVER.pivot[0], LEVER.pivot[1], 0.142]);
    circle(ctx, cam, LEVER.pivot[0], LEVER.pivot[1], 0.142, 0.034, brassGrad(ctx, p2.x, p2.y, 28), '#2E2109', 2);
    bar(ctx, cam, links.points[0].x, links.points[0].y, links.points[1].x, links.points[1].y, 0.015, 0.14, '#BFA04B', '#2E2109');
    bar(ctx, cam, links.points[1].x, links.points[1].y, links.points[2].x, links.points[2].y, 0.015, 0.142, '#BFA04B', '#2E2109');
    circle(ctx, cam, links.points[1].x, links.points[1].y, 0.144, 0.019, '#3A2C12');
    const p3 = screenOf(cam, [LINK_PIN[0], LINK_PIN[1], 0.143]);
    circle(ctx, cam, LINK_PIN[0], LINK_PIN[1], 0.143, 0.021, brassGrad(ctx, p3.x, p3.y, 26), '#2E2109', 1.8);
  }

  // ---- final grade layers ----
  // warm/cool split tone
  const st = ctx.createLinearGradient(0, 0, W * 0.6, H);
  st.addColorStop(0, 'rgba(255,214,160,0.07)'); st.addColorStop(1, 'rgba(30,40,70,0.10)');
  ctx.fillStyle = st; ctx.fillRect(0, 0, W, H);
  // vignette (stronger, cinematic)
  const vg = ctx.createRadialGradient(W / 2, H * 0.46, H * 0.22, W / 2, H * 0.5, H * 0.78);
  vg.addColorStop(0, 'rgba(20,12,6,0)'); vg.addColorStop(0.75, 'rgba(20,12,6,0.10)'); vg.addColorStop(1, 'rgba(16,9,4,0.30)');
  ctx.fillStyle = vg; ctx.fillRect(0, 0, W, H);
  // film grain (deterministic tile)
  const gp = grainPattern(ctx);
  if (gp) {
    ctx.save();
    ctx.globalAlpha = 0.045;
    ctx.globalCompositeOperation = 'overlay';
    ctx.fillStyle = gp;
    ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }
}
