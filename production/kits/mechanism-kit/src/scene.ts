/**
 * scene.ts — D2 MECHANICAL SYSTEM compositor (2.5D, spec docs/D2-MECHANICAL-SYSTEM-SPEC.md).
 * Victorian brass-and-mahogany mechanism on a field-journal page.
 *
 * LAWS:
 *  - EVERY animated quantity = pure function of ONE master crank θ(t) (precomputed
 *    table, deterministic; speed profile = the only time-varying input in the system).
 *  - Painter's order explicit z-layers (camera stays in the z>0 hemisphere).
 *  - Shadows derived from the SAME geometry as parts (P5 law).
 *  - No Date/Math.random → double-render byte-identical.
 *  - Palette: PAPER #F5EAD4 · INK #302B26 · RED #AD4032 · SAGE #566C5B ·
 *    brass #D4AF37→#8C6A2D · mahogany #6B4226/#4A2B18 · iron #5C5C5C.
 */
import {gearAngle, gearTeeth, crankSliderPos, linkAngle, dialNeedle} from './kernel/mech-kernel';
import {project, cameraAt, shadowOf, CamKey, Camera, Vec3} from './kernel/render-kernel';

export const W = 1080, H = 1920, DURATION = 450, FPS = 30;

/* ================= MASTER CRANK θ(t) — the ONLY time input ================= */
const sstep = (x: number) => { const t = Math.min(1, Math.max(0, x)); return t * t * (3 - 2 * t); };

function speedAt(f: number): number {
  if (f < 60) return 0.008;                                     // hero residual
  if (f < 150) return 0.008 + (0.06 - 0.008) * sstep((f - 60) / 90); // ramp up
  if (f < 300) return 0.06;                                     // steady
  if (f < 400) return 0.06 + (0.012 - 0.06) * sstep((f - 300) / 100); // settle
  return 0.012;                                                 // hold residual
}

export const THETA: number[] = (() => {
  const t = [0.35];
  for (let f = 1; f <= DURATION; f++) t.push(t[f - 1] + speedAt(f - 0.5));
  return t;
})();
export const thetaAt = (f: number): number => THETA[Math.min(DURATION, Math.max(0, Math.round(f)))];

/* ================= GEOMETRY CONSTANTS (not animation state) ================= */
const M = 0.024;                       // gear module
const G1 = {N: 24, c: [-0.55, 1.18] as [number, number]};
const MU12 = (-25 * Math.PI) / 180;    // mesh direction G1→G2
const MU23 = (35 * Math.PI) / 180;
const MU34 = (-50 * Math.PI) / 180;
const ctr = (a: [number, number], b: [number, number], mu: number, d: number): [number, number] =>
  [a[0] + d * Math.cos(mu), a[1] + d * Math.sin(mu)];
const G2 = {N: 16, c: ctr(G1.c, [0, 0], MU12, ((24 + 16) * M) / 2)};
const G3 = {N: 32, c: ctr(G2.c, [0, 0], MU23, ((16 + 32) * M) / 2)};
const G4 = {N: 12, c: ctr(G3.c, [0, 0], MU34, ((32 + 12) * M) / 2)};

/* mesh phases: teeth interleave at the mesh line for ALL θ (algebra in kit README) */
function meshA(mu: number, Ni: number, Nj: number, si: number, Ai: number) {
  const sj = -(Ni / Nj) * si;
  const pj2 = Math.PI / Nj;                                  // p_j/2
  const Aj = mu + Math.PI + pj2 - (sj * (mu - Ai)) / si;     // mod p_j kept implicit
  const phi = Aj + (Ni / Nj) * Ai;
  return {sj, Aj, phi};
}
const PH2 = meshA(MU12, 24, 16, 1, 0);
const PH3 = meshA(MU23, 16, 32, PH2.sj, PH2.Aj);
const PH4 = meshA(MU34, 32, 12, PH3.sj, PH3.Aj);

const CRANK_R = 0.16, ROD_L = 0.55;                          // crank-slider
const FLY = {c: [-0.55, 0.66] as [number, number], r: 0.28};
const PULLEY = {c: [0.18, 0.62] as [number, number], r: 0.10};
const DIAL = {c: [0.62, 0.35] as [number, number], rFace: 0.26, rBezel: 0.29};
const LEVER = {pivot: [0.10, 0.34] as [number, number], len: 0.30};
const LINK_PIN = [0.46, 0.44] as [number, number];           // dial drive pin
const NEEDLE_PHASE = -Math.PI / 2 + 0.6;

/* ================= PART POSES — every one = fn(θ) ONLY ================= */
export type PoseFn = (th: number) => number;
export const PARTS_REGISTER: {id: string; name: string; pose: PoseFn}[] = [
  {id: '01', name: 'gear drive (N24)',          pose: (th) => th},
  {id: '02', name: 'gear 2 (N16)',              pose: (th) => gearAngle(th, 24 / 16, PH2.phi)},
  {id: '03', name: 'gear 3 (N32)',              pose: (th) => gearAngle(gearAngle(th, 24 / 16, PH2.phi), 16 / 32, PH3.phi)},
  {id: '04', name: 'gear 4 (N12)',              pose: (th) => gearAngle(gearAngle(gearAngle(th, 24 / 16, PH2.phi), 16 / 32, PH3.phi), 32 / 12, PH4.phi)},
  {id: '05', name: 'crank wheel',               pose: (th) => th},
  {id: '06', name: 'connecting rod',            pose: (th) => crankSliderPos(th, CRANK_R, ROD_L).rodAngle},
  {id: '07', name: 'piston',                    pose: (th) => crankSliderPos(th, CRANK_R, ROD_L).x},
  {id: '08', name: 'flywheel',                  pose: (th) => th},
  {id: '09', name: 'lever',                     pose: (th) => leverAngle(th)},
  {id: '10', name: 'link A',                    pose: (th) => linksOf(th).angle},
  {id: '11', name: 'link B (end x)',            pose: (th) => linksOf(th).end.x},
  {id: '12', name: 'dial face (static)',        pose: () => 0},
  {id: '13', name: 'dial needle',               pose: (th) => dialNeedle(gearAngle(th, 24 / 16, PH2.phi), -2.4)},
  {id: '14', name: 'governor belt wheel',       pose: (th) => gearAngle(th, 0.6, 0.77)},
  {id: '15', name: 'escapement anchor',         pose: (th) => linkAngle({x: G4.c[0], y: G4.c[1], angle: gearAngle(gearAngle(gearAngle(th, 24 / 16, PH2.phi), 16 / 32, PH3.phi), 32 / 12, PH4.phi) * 1.1}, [0.16]).angle},
];

/* pose helpers shared by registry + drawing */
function pistonX(th: number) { return G1.c[0] - crankSliderPos(th, CRANK_R, ROD_L).x; }
function pinAt(th: number): [number, number] {
  return [G1.c[0] + CRANK_R * Math.cos(th), G1.c[1] + CRANK_R * Math.sin(th)];
}
function leverAngle(th: number): number {
  return linkAngle({x: LEVER.pivot[0], y: LEVER.pivot[1], target: {x: pistonX(th), y: 1.02}}, [LEVER.len]).angle;
}
function linksOf(th: number) {
  const a = leverAngle(th);
  const tip = {x: LEVER.pivot[0] + Math.cos(a) * LEVER.len, y: LEVER.pivot[1] + Math.sin(a) * LEVER.len};
  return linkAngle({x: tip.x, y: tip.y, target: {x: LINK_PIN[0], y: LINK_PIN[1]}}, [0.135, 0.115]);
}

/* ================= CAMERA (spec §3 beats) ================= */
export const CAM_KEYS: CamKey[] = [
  {f: 0,   pos: [0.35, 1.62, 6.60], target: [-0.15, 0.92, 0.06], fov: 42},    // hero: whole mechanism + page
  {f: 60,  pos: [0.10, 1.55, 6.25], target: [-0.16, 0.95, 0.06], fov: 41.8},
  {f: 150, pos: [-1.20, 1.42, 6.20], target: [-0.18, 1.00, 0.06], fov: 41.5}, // approach + arc start
  {f: 225, pos: [-3.10, 1.45, 5.20], target: [-0.25, 0.98, 0.06], fov: 41.5}, // orbit apex — WHOLE mechanism (battery item 4)
  {f: 300, pos: [-2.40, 1.30, 2.60], target: [-1.05, 1.18, 0.06], fov: 37},   // push in: piston
  {f: 370, pos: [0.85, 0.85, 2.10], target: [0.62, 0.35, 0.13], fov: 36},     // settle on dial
  {f: 450, pos: [1.00, 0.80, 1.95], target: [0.62, 0.34, 0.13], fov: 35.5},   // hold + drift
];

/* ================= DRAW HELPERS ================= */
type Ctx = CanvasRenderingContext2D;

function poly(ctx: Ctx, pts: Vec3[], cam: Camera, fill: string | CanvasGradient, stroke?: string, lw = 2) {
  ctx.beginPath();
  for (let i = 0; i < pts.length; i++) {
    const p = project(pts[i], cam, W, H);
    if (i === 0) ctx.moveTo(p.x, p.y); else ctx.lineTo(p.x, p.y);
  }
  ctx.closePath();
  ctx.fillStyle = fill;
  ctx.fill();
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = lw; ctx.stroke(); }
}

function boxFaces(x0: number, x1: number, y0: number, y1: number, z0: number, z1: number) {
  return {
    front: [[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]] as Vec3[],
    top:   [[x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0]] as Vec3[],
    sideL: [[x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0]] as Vec3[],
    sideR: [[x1, y0, z0], [x1, y0, z1], [x1, y1, z1], [x1, y1, z0]] as Vec3[],
  };
}

function drawBox(ctx: Ctx, cam: Camera, x0: number, x1: number, y0: number, y1: number, z0: number, z1: number, front: string, side: string, top: string) {
  const f = boxFaces(x0, x1, y0, y1, z0, z1);
  poly(ctx, f.sideL, cam, side);
  poly(ctx, f.sideR, cam, side);
  poly(ctx, f.top, cam, top);
  poly(ctx, f.front, cam, front, '#302B26', 2.5);
}

function gearPoly(thN: number, module: number, angle: number, cx: number, cy: number, z: number): Vec3[] {
  const prof = gearTeeth(thN, module);
  const c = Math.cos(angle), s = Math.sin(angle);
  return prof.points.map((p) => [cx + p.x * c - p.y * s, cy + p.x * s + p.y * c, z] as Vec3);
}

function drawGear(ctx: Ctx, cam: Camera, N: number, angle: number, cx: number, cy: number, z: number) {
  const prof = gearTeeth(N, M);
  // extrusion (dark side, offset opposite light)
  poly(ctx, gearPoly(N, M, angle, cx + 0.011, cy + 0.007, z - 0.020), cam, '#6E5426');
  // face: brass radial gradient
  const c2 = project([cx, cy, z], cam, W, H);
  const rPx = (project([cx + prof.outerR, cy, z], cam, W, H).x - c2.x) || 40;
  const g = ctx.createRadialGradient(c2.x - rPx * 0.3, c2.y - rPx * 0.35, rPx * 0.15, c2.x, c2.y, Math.abs(rPx) * 1.15);
  g.addColorStop(0, '#E8C876'); g.addColorStop(0.55, '#C9A227'); g.addColorStop(1, '#8C6A2D');
  poly(ctx, gearPoly(N, M, angle, cx, cy, z), cam, g, '#3A2C12', 2.5);
  // spokes + hub (pure functions of angle)
  const rr = prof.rootR * 0.92;
  for (let k = 0; k < 4; k++) {
    const a = angle + (k * Math.PI) / 2 + Math.PI / 4;
    poly(ctx, [
      [cx + Math.cos(a - 0.16) * prof.rootR * 0.30, cy + Math.sin(a - 0.16) * prof.rootR * 0.30, z + 0.001],
      [cx + Math.cos(a + 0.16) * prof.rootR * 0.30, cy + Math.sin(a + 0.16) * prof.rootR * 0.30, z + 0.001],
      [cx + Math.cos(a + 0.10) * rr, cy + Math.sin(a + 0.10) * rr, z + 0.001],
      [cx + Math.cos(a - 0.10) * rr, cy + Math.sin(a - 0.10) * rr, z + 0.001],
    ], cam, '#A8862E');
  }
  circle(ctx, cam, cx, cy, z + 0.002, prof.rootR * 0.30, '#7A5E24', '#3A2C12');
  circle(ctx, cam, cx, cy, z + 0.003, prof.rootR * 0.12, '#3A2C12');
}

function circle(ctx: Ctx, cam: Camera, cx: number, cy: number, z: number, r: number, fill: string, stroke?: string) {
  const N = 40;
  const pts: Vec3[] = [];
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2;
    pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r, z]);
  }
  poly(ctx, pts, cam, fill, stroke, 2);
}

function bar(ctx: Ctx, cam: Camera, ax: number, ay: number, bx: number, by: number, w: number, z: number, fill: string, stroke = '#2B2118') {
  const dx = bx - ax, dy = by - ay, l = Math.hypot(dx, dy) || 1;
  const px = (-dy / l) * w, py = (dx / l) * w;
  poly(ctx, [
    [ax + px, ay + py, z], [bx + px, by + py, z], [bx - px, by - py, z], [ax - px, ay - py, z],
  ], cam, fill, stroke, 2);
}

function shadowPoly(ctx: Ctx, cam: Camera, pts: Vec3[], alpha = 0.13) {
  const sp = pts.map((p) => shadowOf(p, 0));
  poly(ctx, sp, cam, `rgba(48,43,38,${alpha})`);
}

function shadowCircle(ctx: Ctx, cam: Camera, cx: number, cy: number, z: number, r: number, alpha = 0.13) {
  const N = 28, pts: Vec3[] = [];
  for (let i = 0; i < N; i++) {
    const a = (i / N) * Math.PI * 2;
    pts.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r, z]);
  }
  shadowPoly(ctx, cam, pts, alpha);
}

/* ================= drawScene ================= */
export function drawScene(ctx: Ctx, frame: number) {
  const cam = cameraAt(CAM_KEYS, frame);
  const th = thetaAt(frame);

  // --- journal page (3D quad + ruled lines + border) ---
  const pageG = ctx.createLinearGradient(0, 0, 0, H);
  pageG.addColorStop(0, '#F7EEDC'); pageG.addColorStop(0.55, '#F1E4CB'); pageG.addColorStop(1, '#E6D6B8');
  poly(ctx, [[-3.2, 0, -2.6], [3.2, 0, -2.6], [3.2, 0, 3.0], [-3.2, 0, 3.0]], cam, pageG);
  for (let z = -1.6; z <= 2.4; z += 0.34) {
    poly(ctx, [[-2.8, 0.001, z], [2.8, 0.001, z], [2.8, 0.001, z + 0.012], [-2.8, 0.001, z + 0.012]], cam, 'rgba(48,43,38,0.045)');
  }
  poly(ctx, [[-2.15, 0.002, -1.75], [2.15, 0.002, -1.75], [2.15, 0.002, -1.72], [-2.15, 0.002, -1.72]], cam, 'rgba(48,43,38,0.28)');
  poly(ctx, [[-2.15, 0.002, 2.35], [2.15, 0.002, 2.35], [2.15, 0.002, 2.38], [-2.15, 0.002, 2.38]], cam, 'rgba(48,43,38,0.28)');
  poly(ctx, [[-2.15, 0.002, -1.75], [-2.12, 0.002, -1.75], [-2.12, 0.002, 2.38], [-2.15, 0.002, 2.38]], cam, 'rgba(48,43,38,0.28)');
  poly(ctx, [[2.12, 0.002, -1.75], [2.15, 0.002, -1.75], [2.15, 0.002, 2.38], [2.12, 0.002, 2.38]], cam, 'rgba(48,43,38,0.28)');

  // --- shadows on the page (SAME geometry, P5) ---
  shadowPoly(ctx, cam, boxFaces(-1.55, 1.25, 0, 0.10, -0.28, 0.28).front.concat(boxFaces(-1.55, 1.25, 0, 0.10, -0.28, 0.28).top), 0.16);
  shadowPoly(ctx, cam, boxFaces(-1.45, 1.15, 0.10, 1.72, 0.02, 0.065).front, 0.15);
  shadowCircle(ctx, cam, G1.c[0], G1.c[1], 0.1, 0.32, 0.12);
  shadowCircle(ctx, cam, G3.c[0], G3.c[1], 0.1, 0.42, 0.12);
  shadowCircle(ctx, cam, FLY.c[0], FLY.c[1], 0.1, FLY.r, 0.12);
  shadowCircle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.14, DIAL.rBezel, 0.13);
  shadowPoly(ctx, cam, [[-1.32, 1.06, 0.1], [-0.85, 1.06, 0.1], [-0.85, 1.30, 0.1], [-1.32, 1.30, 0.1]], 0.12);

  // --- plinth + backplate (mahogany) ---
  drawBox(ctx, cam, -1.55, 1.25, 0, 0.10, -0.28, 0.28, '#4A2B18', '#35200F', '#5C3A21');
  drawBox(ctx, cam, -1.45, 1.15, 0.10, 1.72, 0.02, 0.065, '#6B4226', '#432812', '#7A4E2D');
  for (const [sx, sy] of [[-1.36, 0.24], [1.06, 0.24], [-1.36, 1.58], [1.06, 1.58]] as [number, number][]) {
    circle(ctx, cam, sx, sy, 0.068, 0.035, '#C9A227', '#3A2C12');
    circle(ctx, cam, sx, sy, 0.070, 0.014, '#8C6A2D');
  }

  // --- shafts (behind gears) ---
  bar(ctx, cam, G1.c[0], 0.38, G1.c[0], 1.30, 0.018, 0.085, '#5C5C5C');
  for (const g of [G2, G3, G4]) bar(ctx, cam, g.c[0], g.c[1] - 0.10, g.c[0], g.c[1] + 0.10, 0.015, 0.085, '#5C5C5C');

  // --- belt (flywheel → pulley), both = f(θ) ---
  {
    const [x1, y1] = FLY.c, [x2, y2] = PULLEY.c;
    const d = Math.hypot(x2 - x1, y2 - y1);
    const a = Math.atan2(y2 - y1, x2 - x1), b = Math.acos((FLY.r - PULLEY.r) / d);
    for (const s of [1, -1]) {
      const t1 = a + s * b, t2 = a + s * b;
      bar(ctx, cam,
        x1 + Math.cos(t1) * FLY.r, y1 + Math.sin(t1) * FLY.r,
        x2 + Math.cos(t2) * PULLEY.r, y2 + Math.sin(t2) * PULLEY.r,
        0.012, 0.078, '#3B2A1A');
    }
  }

  // --- flywheel (part 08) + governor pulley (part 14) ---
  const thBelt = gearAngle(th, 0.6, 0.77);
  // flywheel (part 08): smooth heavy rim disc — belt runs on FLY.r
  circle(ctx, cam, FLY.c[0] + 0.011, FLY.c[1] + 0.007, 0.085, FLY.r, '#6E5426');
  circle(ctx, cam, FLY.c[0], FLY.c[1], 0.095, FLY.r, '#C9A227', '#3A2C12');
  for (let k = 0; k < 4; k++) {
    const a = th + (k * Math.PI) / 2;  // spokes rotate with θ (part of the flywheel body)
    bar(ctx, cam,
      FLY.c[0] + Math.cos(a) * FLY.r * 0.22, FLY.c[1] + Math.sin(a) * FLY.r * 0.22,
      FLY.c[0] + Math.cos(a) * FLY.r * 0.86, FLY.c[1] + Math.sin(a) * FLY.r * 0.86,
      0.030, 0.097, '#A8862E');
  }
  circle(ctx, cam, FLY.c[0], FLY.c[1], 0.098, FLY.r * 0.62, '#7A5E24', '#3A2C12');
  circle(ctx, cam, FLY.c[0], FLY.c[1], 0.100, FLY.r * 0.20, '#3A2C12');
  drawGear(ctx, cam, 12, thBelt, PULLEY.c[0], PULLEY.c[1], 0.10);

  // --- gear train (parts 01–04) ---
  const th2 = gearAngle(th, 24 / 16, PH2.phi);
  const th3 = gearAngle(th2, 16 / 32, PH3.phi);
  const th4 = gearAngle(th3, 32 / 12, PH4.phi);
  drawGear(ctx, cam, G1.N, th, G1.c[0], G1.c[1], 0.095);
  drawGear(ctx, cam, G2.N, th2, G2.c[0], G2.c[1], 0.10);
  drawGear(ctx, cam, G3.N, th3, G3.c[0], G3.c[1], 0.105);
  drawGear(ctx, cam, G4.N, th4, G4.c[0], G4.c[1], 0.11);

  // --- escapement anchor (part 15) on G4 shaft ---
  {
    const esc = linkAngle({x: G4.c[0], y: G4.c[1], angle: th4 * 1.1}, [0.16]);
    bar(ctx, cam, G4.c[0], G4.c[1], esc.end.x, esc.end.y, 0.014, 0.112, '#5C5C5C');
    circle(ctx, cam, esc.end.x, esc.end.y, 0.114, 0.028, '#8C6A2D', '#3A2C12');
  }

  // --- crank wheel + pin (part 05) + piston (07) + rod (06) ---
  const pin = pinAt(th);
  const px = pistonX(th);
  circle(ctx, cam, G1.c[0], G1.c[1], 0.105, 0.20, '#8C6A2D', '#3A2C12');  // crank disc
  circle(ctx, cam, pin[0], pin[1], 0.108, 0.030, '#C9A227', '#3A2C12');
  // cylinder + piston head
  drawBox(ctx, cam, -1.34, -0.84, 1.04, 1.32, 0.10, 0.115, '#4A4A4A', '#333', '#5C5C5C');
  drawBox(ctx, cam, px - 0.055, px + 0.055, 1.085, 1.275, 0.115, 0.13, '#6E6E6E', '#4A4A4A', '#8A8A8A');
  bar(ctx, cam, pin[0], pin[1], px, (1.085 + 1.275) / 2, 0.020, 0.128, '#7A7A7A');

  // --- lever (09) + links (10–11) ---
  const lA = leverAngle(th);
  const tip = {x: LEVER.pivot[0] + Math.cos(lA) * LEVER.len, y: LEVER.pivot[1] + Math.sin(lA) * LEVER.len};
  const links = linksOf(th);
  bar(ctx, cam, LEVER.pivot[0], LEVER.pivot[1], tip.x, tip.y, 0.022, 0.14, '#C9A227', '#3A2C12');
  circle(ctx, cam, LEVER.pivot[0], LEVER.pivot[1], 0.142, 0.032, '#8C6A2D', '#3A2C12');
  bar(ctx, cam, links.points[0].x, links.points[0].y, links.points[1].x, links.points[1].y, 0.014, 0.14, '#A8862E');
  bar(ctx, cam, links.points[1].x, links.points[1].y, links.points[2].x, links.points[2].y, 0.014, 0.142, '#A8862E');
  circle(ctx, cam, links.points[1].x, links.points[1].y, 0.144, 0.018, '#3A2C12');

  // --- dial (12 face + 13 needle) ---
  circle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.13, DIAL.rBezel, '#8C6A2D', '#3A2C12');
  circle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.132, DIAL.rFace, '#F5EAD4', '#3A2C12');
  for (let k = 0; k < 12; k++) {
    const a = (k / 12) * Math.PI * 2 + NEEDLE_PHASE;
    bar(ctx, cam,
      DIAL.c[0] + Math.cos(a) * DIAL.rFace * 0.78, DIAL.c[1] + Math.sin(a) * DIAL.rFace * 0.78,
      DIAL.c[0] + Math.cos(a) * DIAL.rFace * 0.96, DIAL.c[1] + Math.sin(a) * DIAL.rFace * 0.96,
      0.008, 0.134, '#302B26');
  }
  const nA = dialNeedle(th2, -2.4) + NEEDLE_PHASE;
  bar(ctx, cam,
    DIAL.c[0] - Math.cos(nA) * DIAL.rFace * 0.18, DIAL.c[1] - Math.sin(nA) * DIAL.rFace * 0.18,
    DIAL.c[0] + Math.cos(nA) * DIAL.rFace * 0.80, DIAL.c[1] + Math.sin(nA) * DIAL.rFace * 0.80,
    0.013, 0.15, '#AD4032', '#5E1F16');
  circle(ctx, cam, DIAL.c[0], DIAL.c[1], 0.152, 0.030, '#302B26');

  // --- grade: vignette (style law; NO bloom) ---
  const vg = ctx.createRadialGradient(W / 2, H / 2, H * 0.28, W / 2, H / 2, H * 0.72);
  vg.addColorStop(0, 'rgba(48,43,38,0)'); vg.addColorStop(1, 'rgba(48,43,38,0.14)');
  ctx.fillStyle = vg;
  ctx.fillRect(0, 0, W, H);
}
