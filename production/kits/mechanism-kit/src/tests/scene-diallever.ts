/**
 * scene-diallever.ts — A3 part 2 test scene: slider-crank → slotted lever → slotted lever → sector gear → dial.
 * Owner: Claude 2 (claude-b). Test scene against mech-kernel.ts (ADR-0021 five functions ONLY; no IK, no springs).
 *
 * LAWS (same as D2):
 *  1. Every animated quantity is a pure function of ONE master crank angle θ(t). PoseFn = (th:number)=>number, nothing else.
 *  2. Deterministic: no Date / Math.random / globals mutated; the only table (THETA) is built from fixed arithmetic.
 *  3. Depth order is explicit: LAYER_DEFS carries draw index + z-band + exact shape for the CURRENT θ, in the tuple
 *     format of tools/depth-audit.mjs rev-C: [draw, name, z0, z1, shape]. Ties (same-plane gear meshes) are declared.
 *
 * CAUSAL CHAIN (the point of this scene — every link is physically attached, nothing is "aimed at empty space"):
 *   θ → crank pin → rod → slider → tappet pin T
 *     → lever 1 is a SLOTTED link: its direction is exactly atan2(T − pivot) (linkAngle with target), the tappet pin
 *       slides in the slot, the lever extends past it (LEN1 ≥ |T − pivot| for all θ, asserted in selfCheck)
 *     → lever 2 is a SLOTTED link riding a pin at lever 1's tip E1 (same construction, LEN2 ≥ |E1 − pivot2|)
 *     → a gear sector on lever 2's pivot meshes a dial pinion (ratio RS/RP, external mesh reverses: dialNeedle)
 *     → needle.
 *  linkAngle is used for what it truly is: ONE straight bar aimed at a target (slot semantics). It is NOT used as a
 *  multi-joint chain (the kernel's chain is collinear by construction).
 */
import {gearAngle, gearTeeth, crankSliderPos, linkAngle, dialNeedle} from '../kernel/mech-kernel';

export const W = 1080, H = 1920, FPS = 30, DURATION = 300;

/* ================= MASTER CRANK θ(t) ================= */
const sstep = (x: number): number => { const t = Math.min(1, Math.max(0, x)); return t * t * (3 - 2 * t); };
function speedAt(f: number): number {              // rad/frame; never reaches 0 ("motion never fully stops")
  if (f < 45) return 0.010;
  if (f < 120) return 0.010 + (0.070 - 0.010) * sstep((f - 45) / 75);
  if (f < 220) return 0.070;
  if (f < 285) return 0.070 + (0.014 - 0.070) * sstep((f - 220) / 65);
  return 0.014;
}
export const THETA: number[] = (() => {
  const t = [0.35];
  for (let f = 1; f <= DURATION; f++) t.push(t[f - 1] + speedAt(f - 0.5));
  return t;
})();
export const thetaAt = (f: number): number => THETA[Math.min(DURATION, Math.max(0, Math.round(f)))];

/* ================= GEOMETRY (plate units, y up) ================= */
const MOD = 0.016;
const C: [number, number] = [-0.60, 0.20];            // crank / pinion A axis
const CRANK_R = 0.16, ROD_L = 0.55, TAPPET_H = 0.09;
const NA = 16, NB = 24;                               // pinion A, gear B
const MU_AB = -Math.PI / 2;                           // line of centres A→B
const B_C: [number, number] = [C[0] + ((NA + NB) * MOD / 2) * Math.cos(MU_AB), C[1] + ((NA + NB) * MOD / 2) * Math.sin(MU_AB)];
const GOV: {c: [number, number]; r: number} = {c: [0.05, -0.15], r: 0.10};
const L1P: [number, number] = [-0.05, 0.78], LEN1 = 0.58;
const L2P: [number, number] = [0.28, 0.52], LEN2 = 0.66;
const NS = 18, NP = 10;                               // sector gear on lever 2, dial pinion
const MU_SP = 0;                                      // line of centres sector→pinion
const DIAL_C: [number, number] = [L2P[0] + ((NS + NP) * MOD / 2) * Math.cos(MU_SP), L2P[1] + ((NS + NP) * MOD / 2) * Math.sin(MU_SP)];
const DIAL_R = 0.20;
const SECTOR_RATIO = NS / NP;                         // 1.8 (needle swing = 1.8 × lever-2 swing)
const NEEDLE_PHASE = -Math.PI / 2 - 0.4;

/** assembly phase so the teeth mesh (same closed form as D2 scene.ts meshA; verified numerically in meshError) */
function meshPhase(mu: number, Ni: number, Nj: number): number {
  const Aj = mu + Math.PI + Math.PI / Nj + (Ni / Nj) * mu; // driver angle 0 at θ=0 ⇒ phi = Aj
  return Aj;
}
const PH_B = meshPhase(MU_AB, NA, NB);

/* ================= PURE KINEMATICS (all take θ only) ================= */
const crank = (th: number) => crankSliderPos(th, CRANK_R, ROD_L);
const pinAt = (th: number): [number, number] => { const k = crank(th); return [C[0] + k.pinX, C[1] + k.pinY]; };
const sliderAt = (th: number): [number, number] => [C[0] + crank(th).x, C[1]];
const tappetAt = (th: number): {x: number; y: number} => { const s = sliderAt(th); return {x: s[0], y: s[1] + TAPPET_H}; };
const lever1 = (th: number) => linkAngle({x: L1P[0], y: L1P[1], target: tappetAt(th)}, [LEN1]);
const lever2 = (th: number) => linkAngle({x: L2P[0], y: L2P[1], target: lever1(th).end}, [LEN2]);
const gearBAngle = (th: number): number => gearAngle(th, NA / NB, PH_B);
const sectorAngle = (th: number): number => lever2(th).angle;                 // sector gear is fixed to lever 2
const pinionAngle = (th: number): number => dialNeedle(sectorAngle(th), SECTOR_RATIO, phaseSP);
const needleAngle = (th: number): number => dialNeedle(sectorAngle(th), SECTOR_RATIO, phaseSP) + NEEDLE_PHASE;
/** the pinion/needle phase that keeps the sector↔pinion teeth meshed at lever-2's rest angle (computed once, pure const) */
const phaseSP = (() => {
  // sector tooth phase = lever-2 angle a; pinion angle = −(NS/NP)·a + φ. Mesh closed form with driver angle a, line of centres MU_SP.
  return meshPhase(MU_SP, NS, NP);
})();

/* ================= COUPLING REGISTRY (every part = pure fn of θ + the kernel function that produces it) ================= */
export type PoseFn = (th: number) => number;
export interface Part { id: string; name: string; kernel: string; pose: PoseFn; }
export const PARTS_REGISTER: Part[] = [
  {id: '01', name: 'crank wheel',            kernel: 'identity (master θ)',                pose: (th) => th},
  {id: '02', name: 'pinion A (N16)',         kernel: 'identity (coaxial with crank)',      pose: (th) => th},
  {id: '03', name: 'gear B (N24)',           kernel: 'gearAngle(θ, 16/24, φ)',             pose: gearBAngle},
  {id: '04', name: 'ticker arm',             kernel: 'linkAngle({angle: 0.5·gearB}, [0.12])', pose: (th) => linkAngle({x: B_C[0], y: B_C[1], angle: gearBAngle(th) * 0.5}, [0.12]).angle},
  {id: '05', name: 'governor wheel',         kernel: 'gearAngle(θ, 0.6, 0.77)',            pose: (th) => gearAngle(th, 0.6, 0.77)},
  {id: '06', name: 'connecting rod',         kernel: 'crankSliderPos.rodAngle',            pose: (th) => crank(th).rodAngle},
  {id: '07', name: 'slider (abs x)',         kernel: 'crankSliderPos.x',                   pose: (th) => sliderAt(th)[0]},
  {id: '08', name: 'lever 1 angle',          kernel: 'linkAngle(target = tappet)',         pose: (th) => lever1(th).angle},
  {id: '09', name: 'lever 1 slot travel',    kernel: 'linkAngle (|tappet − pivot|)',       pose: (th) => Math.hypot(tappetAt(th).x - L1P[0], tappetAt(th).y - L1P[1])},
  {id: '10', name: 'lever 2 angle',          kernel: 'linkAngle(target = lever1 tip)',     pose: (th) => lever2(th).angle},
  {id: '11', name: 'lever 2 slot travel',    kernel: 'linkAngle (|E1 − pivot2|)',          pose: (th) => Math.hypot(lever1(th).end.x - L2P[0], lever1(th).end.y - L2P[1])},
  {id: '12', name: 'sector gear (N18)',      kernel: 'identity of lever 2 angle',          pose: sectorAngle},
  {id: '13', name: 'dial pinion (N10)',      kernel: 'dialNeedle(a2, 1.8, φ)',             pose: pinionAngle},
  {id: '14', name: 'dial needle',            kernel: 'dialNeedle(a2, 1.8, φ) + face phase', pose: needleAngle},
];

/* ================= SHAPES + LAYER TABLE (depth-audit rev-C tuple format) ================= */
export type Shape =
  | ['box', number, number, number, number]
  | ['circle', number, number, number]
  | ['seg', number, number, number, number, number];
export type Layer = [number, string, number, number, Shape];
interface LayerDef { draw: number; name: string; z0: number; z1: number; shape: (th: number) => Shape; }
const sizeA = gearTeeth(NA, MOD), sizeB = gearTeeth(NB, MOD), sizeS = gearTeeth(NS, MOD), sizeP = gearTeeth(NP, MOD);

export const LAYER_DEFS: LayerDef[] = [
  {draw: 1,  name: 'plate',        z0: 0.000, z1: 0.020, shape: () => ['box', -0.95, 0.85, -0.45, 1.00]},
  {draw: 2,  name: 'rail',         z0: 0.025, z1: 0.040, shape: () => ['box', -0.38, 0.20, 0.13, 0.27]},
  {draw: 3,  name: 'crank wheel',  z0: 0.040, z1: 0.055, shape: () => ['circle', C[0], C[1], 0.20]},
  {draw: 4,  name: 'sector gear',  z0: 0.060, z1: 0.080, shape: () => ['circle', L2P[0], L2P[1], sizeS.outerR]},
  {draw: 5,  name: 'dial pinion',  z0: 0.060, z1: 0.080, shape: () => ['circle', DIAL_C[0], DIAL_C[1], sizeP.outerR]},
  {draw: 6,  name: 'gear B',       z0: 0.060, z1: 0.080, shape: () => ['circle', B_C[0], B_C[1], sizeB.outerR]},
  {draw: 7,  name: 'pinion A',     z0: 0.060, z1: 0.080, shape: () => ['circle', C[0], C[1], sizeA.outerR]},
  {draw: 8,  name: 'governor',     z0: 0.060, z1: 0.080, shape: () => ['circle', GOV.c[0], GOV.c[1], GOV.r]},
  {draw: 9,  name: 'ticker arm',   z0: 0.085, z1: 0.095, shape: (th) => { const e = linkAngle({x: B_C[0], y: B_C[1], angle: gearBAngle(th) * 0.5}, [0.12]).end; return ['seg', B_C[0], B_C[1], e.x, e.y, 0.012]; }},
  {draw: 10, name: 'slider',       z0: 0.090, z1: 0.110, shape: (th) => { const s = sliderAt(th); return ['box', s[0] - 0.06, s[0] + 0.06, 0.15, 0.25]; }},
  {draw: 11, name: 'rod',          z0: 0.120, z1: 0.135, shape: (th) => { const p = pinAt(th), s = sliderAt(th); return ['seg', p[0], p[1], s[0], s[1], 0.02]; }},
  {draw: 12, name: 'crank pin',    z0: 0.140, z1: 0.150, shape: (th) => { const p = pinAt(th); return ['circle', p[0], p[1], 0.03]; }},
  {draw: 13, name: 'tappet pin',   z0: 0.155, z1: 0.165, shape: (th) => { const t = tappetAt(th); return ['circle', t.x, t.y, 0.025]; }},
  {draw: 14, name: 'lever 1',      z0: 0.170, z1: 0.185, shape: (th) => { const e = lever1(th).end; return ['seg', L1P[0], L1P[1], e.x, e.y, 0.02]; }},
  {draw: 15, name: 'boss 1',       z0: 0.190, z1: 0.200, shape: () => ['circle', L1P[0], L1P[1], 0.04]},
  {draw: 16, name: 'lever 2',      z0: 0.210, z1: 0.225, shape: (th) => { const e = lever2(th).end; return ['seg', L2P[0], L2P[1], e.x, e.y, 0.02]; }},
  {draw: 17, name: 'boss 2',       z0: 0.230, z1: 0.240, shape: () => ['circle', L2P[0], L2P[1], 0.04]},
  {draw: 18, name: 'dial face',    z0: 0.250, z1: 0.270, shape: () => ['circle', DIAL_C[0], DIAL_C[1], DIAL_R]},
  {draw: 19, name: 'needle',       z0: 0.280, z1: 0.295, shape: (th) => { const a = needleAngle(th); return ['seg', DIAL_C[0] - Math.cos(a) * 0.03, DIAL_C[1] - Math.sin(a) * 0.03, DIAL_C[0] + Math.cos(a) * 0.16, DIAL_C[1] + Math.sin(a) * 0.16, 0.008]; }},
  {draw: 20, name: 'needle hub',   z0: 0.300, z1: 0.310, shape: () => ['circle', DIAL_C[0], DIAL_C[1], 0.03]},
];
/** Same-plane gear meshes are the ONLY declared assembly ties (teeth interleave physically). Each is justified here. */
export const ASSEMBLY_TIES: string[] = [
  ['gear B', 'pinion A'].sort().join('|'),        // A drives B in one z-plane; mesh line of centres MU_AB
  ['dial pinion', 'sector gear'].sort().join('|'),// sector drives pinion in one z-plane; hidden behind the dial face
];
export const layersAt = (th: number): Layer[] => LAYER_DEFS.map((d) => [d.draw, d.name, d.z0, d.z1, d.shape(th)] as Layer);

/* ================= DETERMINISTIC POSE SNAPSHOT ================= */
export const SNAPSHOT_THETAS: number[] = [0, Math.PI / 4, Math.PI / 2, Math.PI, (3 * Math.PI) / 2, 2 * Math.PI, 12.345];
const fx = (v: number): string => { const s = (Math.round(v * 1e9) / 1e9).toFixed(9); return s === '-0.000000000' ? '0.000000000' : s; };
/** canonical string: one line per θ, parts in registry order, 9-decimal fixed. Hash it with sha256 in the test runner. */
export function poseSnapshot(thetas: number[] = SNAPSHOT_THETAS): string {
  return thetas.map((th) => `θ=${fx(th)} ` + PARTS_REGISTER.map((p) => `${p.id}=${fx(p.pose(th))}`).join(' ')).join('\n') + '\n';
}

/* ================= SELF-CHECKS (pure; return findings, never throw on a failed check) ================= */
export interface Finding { check: string; ok: boolean; detail: string; }
export function selfCheck(): Finding[] {
  const out: Finding[] = [];
  const add = (check: string, ok: boolean, detail: string) => out.push({check, ok, detail});
  // 1. purity: registry fns take θ only, repeatable, order-independent
  add('pose arity', PARTS_REGISTER.every((p) => p.pose.length === 1), 'every PoseFn has exactly one parameter (θ)');
  const fwd = PARTS_REGISTER.map((p) => p.pose(1.2345)), rev = [...PARTS_REGISTER].reverse().map((p) => p.pose(1.2345)).reverse();
  add('order independence', fwd.every((v, i) => v === rev[i]), 'same value regardless of evaluation order / repetition');
  // 2. slot constraint: pins stay inside the slots for every θ over several turns
  let slot1 = Infinity, slot2 = Infinity, minT1 = Infinity, maxT1 = -Infinity;
  for (let i = 0; i <= 3600; i++) {
    const th = (i / 3600) * 6 * Math.PI;
    slot1 = Math.min(slot1, LEN1 - Math.hypot(tappetAt(th).x - L1P[0], tappetAt(th).y - L1P[1]));
    slot2 = Math.min(slot2, LEN2 - Math.hypot(lever1(th).end.x - L2P[0], lever1(th).end.y - L2P[1]));
    const a = lever2(th).angle; minT1 = Math.min(minT1, a); maxT1 = Math.max(maxT1, a);
  }
  add('slot 1 reach', slot1 > 0.02, `lever 1 extends ≥ ${slot1.toFixed(4)} past the tappet at worst θ (need > 0)`);
  add('slot 2 reach', slot2 > 0.02, `lever 2 extends ≥ ${slot2.toFixed(4)} past the lever-1 pin at worst θ (need > 0)`);
  add('lever 2 no branch cut', maxT1 - minT1 < Math.PI, `lever-2 angle range ${(minT1 * 180 / Math.PI).toFixed(1)}°..${(maxT1 * 180 / Math.PI).toFixed(1)}° never crosses ±180°`);
  // 3. needle reads a gauge arc (does not spin): swing over all θ
  let nmin = Infinity, nmax = -Infinity;
  for (let i = 0; i <= 3600; i++) { const a = needleAngle((i / 3600) * 6 * Math.PI); nmin = Math.min(nmin, a); nmax = Math.max(nmax, a); }
  add('needle is a gauge, not a spinner', (nmax - nmin) < (3 * Math.PI) / 2, `needle swing ${(((nmax - nmin) * 180) / Math.PI).toFixed(1)}° over 3 crank turns`);
  // 4. smoothness: max per-frame pose step across the film (catches branch-cut jumps / discontinuities)
  let worst = 0, worstId = '';
  for (const p of PARTS_REGISTER) for (let f = 0; f < DURATION; f++) {
    const d = Math.abs(p.pose(thetaAt(f + 1)) - p.pose(thetaAt(f)));
    if (d > worst) { worst = d; worstId = p.id; }
  }
  add('per-frame step bound', worst < 0.5, `largest single-frame pose step ${worst.toFixed(4)} (part ${worstId}); bound 0.5`);
  // 5. mesh residuals
  const m1 = meshError(NA, NB, MOD, MU_AB, (th) => th, gearBAngle), m2 = meshError(NS, NP, MOD, MU_SP, sectorAngle, pinionAngle);
  add('mesh A↔B', m1 < 1e-9, `max tooth/gap misalignment ${m1.toExponential(2)} (plate units)`);
  add('mesh sector↔pinion', m2 < 1e-9, `max tooth/gap misalignment ${m2.toExponential(2)} (plate units)`);
  return out;
}
/** tangential misalignment of driver tooth vs driven gap at the contact point, wrapped to ±p/2 (p = π·module). 0 = perfect mesh. */
export function meshError(Ni: number, Nj: number, mod: number, mu: number, angI: PoseFn, angJ: PoseFn): number {
  const Ri = (mod * Ni) / 2, Rj = (mod * Nj) / 2, p = Math.PI * mod, Pi = (2 * Math.PI) / Ni, Pj = (2 * Math.PI) / Nj;
  const wrap = (v: number, m: number) => v - m * Math.round(v / m);
  let worst = 0;
  for (let i = 0; i <= 720; i++) {
    const th = (i / 720) * 4 * Math.PI + 0.1;
    const arcI = wrap(angI(th) - mu, Pi) * Ri;                          // tooth centre offset from line of centres (along tangent)
    const gapJ = wrap(angJ(th) + Math.PI / Nj - (mu + Math.PI), Pj) * Rj; // gap centre offset on the driven gear
    worst = Math.max(worst, Math.abs(wrap(arcI + gapJ, p)));
  }
  return worst;
}

/* ================= OPTIONAL FLAT DEBUG RENDER (orthographic, reads the SAME layer table the audit reads) ================= */
export function drawDiallever(ctx: CanvasRenderingContext2D, frame: number): void {
  const th = thetaAt(frame), sc = 540, ox = W / 2 + 25, oy = 1180;       // plate units → px (y up)
  const X = (x: number) => ox + x * sc, Y = (y: number) => oy - y * sc;
  const fills: Record<string, string> = {plate: '#5a3a22', rail: '#444', 'crank wheel': '#b08d3e', 'sector gear': '#8a6d2c', 'dial pinion': '#8a6d2c',
    'gear B': '#c9a24a', 'pinion A': '#e0bd62', governor: '#9a7a35', 'ticker arm': '#222', slider: '#8a8a8a', rod: '#6a6a6a', 'crank pin': '#ddd',
    'tappet pin': '#ddd', 'lever 1': '#b56a3a', 'boss 1': '#caa', 'lever 2': '#3a7ab5', 'boss 2': '#aac', 'dial face': '#efe3c4', needle: '#b0321f', 'needle hub': '#222'};
  ctx.fillStyle = '#f2e6cd'; ctx.fillRect(0, 0, W, H);
  const teeth = (cx: number, cy: number, N: number, ang: number) => {
    const prof = gearTeeth(N, MOD); ctx.beginPath();
    prof.points.forEach((q, i) => { const c = Math.cos(ang), s = Math.sin(ang), x = cx + q.x * c - q.y * s, y = cy + q.x * s + q.y * c; i ? ctx.lineTo(X(x), Y(y)) : ctx.moveTo(X(x), Y(y)); });
    ctx.closePath(); ctx.fill(); ctx.stroke();
  };
  for (const [, name, , , sh] of layersAt(th).sort((a, b) => a[0] - b[0])) {
    ctx.fillStyle = fills[name] || '#888'; ctx.strokeStyle = '#201408'; ctx.lineWidth = 3;
    if (name === 'pinion A') teeth(C[0], C[1], NA, th);
    else if (name === 'gear B') teeth(B_C[0], B_C[1], NB, gearBAngle(th));
    else if (name === 'sector gear') teeth(L2P[0], L2P[1], NS, sectorAngle(th));
    else if (name === 'dial pinion') teeth(DIAL_C[0], DIAL_C[1], NP, pinionAngle(th));
    else if (sh[0] === 'box') { ctx.fillRect(X(sh[1]), Y(sh[4]), (sh[2] - sh[1]) * sc, (sh[4] - sh[3]) * sc); ctx.strokeRect(X(sh[1]), Y(sh[4]), (sh[2] - sh[1]) * sc, (sh[4] - sh[3]) * sc); }
    else if (sh[0] === 'circle') { ctx.beginPath(); ctx.arc(X(sh[1]), Y(sh[2]), sh[3] * sc, 0, Math.PI * 2); ctx.fill(); ctx.stroke(); }
    else { ctx.lineCap = 'round'; ctx.strokeStyle = fills[name] || '#888'; ctx.lineWidth = Math.max(4, sh[5] * 2 * sc); ctx.beginPath(); ctx.moveTo(X(sh[1]), Y(sh[2])); ctx.lineTo(X(sh[3]), Y(sh[4])); ctx.stroke(); }
  }
}
