/**
 * mech-kernel.ts — Motion Kernel v2 mechanical primitives (ADR-0021).
 *
 * Scope: exactly five pure functions for D2's coupled mechanism.
 * NOT included (deferred by ADR-0021 until demonstrated need): IK, springs,
 * particles, liquids, cloth, path-following, spec v3.
 *
 * Law: every function is PURE and DETERMINISTIC — same inputs, same output,
 * no Date/Math.random/global state. Every animated quantity in D2 must be a
 * pure function of ONE master crank angle θ(t) (coupling invariant, tested).
 */

/** gearAngle — tooth-phase coupled gear rotation.
 *  θ₂ = −(N₁/N₂)·θ₁ + φ   (external mesh reverses direction)
 *  @param driverAngle θ₁ of the driver gear (radians, continuous — never wrapped)
 *  @param ratio N₁/N₂ (driver teeth / driven teeth)
 *  @param phase φ assembly phase offset (radians)
 */
export function gearAngle(driverAngle: number, ratio: number, phase: number = 0): number {
  if (!Number.isFinite(driverAngle) || !Number.isFinite(ratio) || !Number.isFinite(phase)) {
    throw new Error('gearAngle: non-finite input');
  }
  return -ratio * driverAngle + phase;
}

export interface ToothProfile {
  N: number;          // tooth count
  module: number;     // gear module (pitchR = module * N / 2)
  pitchR: number;
  outerR: number;
  rootR: number;
  /** deterministic closed polyline (N*4 points) in gear-local coords */
  points: Array<{ x: number; y: number }>;
}

/** gearTeeth — deterministic trapezoidal tooth profile (renders through the
 *  existing ADR-0016 projection primitives). Same inputs → identical bytes.
 *  @param N tooth count (integer ≥ 3)
 *  @param module gear module m (pitch radius = m·N/2)
 */
export function gearTeeth(N: number, module: number): ToothProfile {
  if (!Number.isInteger(N) || N < 3) throw new Error('gearTeeth: N must be an integer ≥ 3');
  if (!(module > 0) || !Number.isFinite(module)) throw new Error('gearTeeth: module must be > 0');
  const pitchR = (module * N) / 2;
  const addendum = module * 1.0;
  const dedendum = module * 1.25;
  const outerR = pitchR + addendum;
  const rootR = Math.max(pitchR - dedendum, module * 0.4);
  const toothPitch = (Math.PI * 2) / N;
  // fixed-width trapezoid: root half-width 0.30·pitch, tip half-width 0.14·pitch
  const rootHalf = toothPitch * 0.30;
  const tipHalf = toothPitch * 0.14;
  const points: Array<{ x: number; y: number }> = [];
  for (let k = 0; k < N; k++) {
    const c = k * toothPitch; // tooth centre
    // 4 corners per tooth: root-left, tip-left, tip-right, root-right
    const corners: Array<[number, number]> = [
      [c - rootHalf, rootR],
      [c - tipHalf, outerR],
      [c + tipHalf, outerR],
      [c + rootHalf, rootR],
    ];
    for (const [a, rad] of corners) {
      points.push({ x: Math.cos(a) * rad, y: Math.sin(a) * rad });
    }
  }
  return { N, module, pitchR, outerR, rootR, points };
}

export interface CrankSliderPos {
  /** slider displacement along the cylinder axis (θ=0 → r+l) */
  x: number;
  /** crank pin position (crank rotates in the XY plane, slider along +x) */
  pinX: number;
  pinY: number;
  /** connecting-rod angle from the cylinder axis (radians) */
  rodAngle: number;
}

/** crankSliderPos — classic crank–slider kinematics.
 *  x(θ) = r·cosθ + √(l² − r²·sin²θ),  β(θ) = asin(r·sinθ / l)
 *  Fails loud if the rod is shorter than the crank throw (l < r).
 */
export function crankSliderPos(theta: number, r: number, l: number): CrankSliderPos {
  if (!Number.isFinite(theta) || !(r > 0) || !(l > 0)) {
    throw new Error('crankSliderPos: bad input');
  }
  if (l < r) throw new Error(`crankSliderPos: rod l=${l} shorter than throw r=${r}`);
  const s = Math.sin(theta);
  const c = Math.cos(theta);
  const pinX = r * c;
  const pinY = r * s;
  const x = pinX + Math.sqrt(l * l - (r * s) * (r * s));
  const rodAngle = Math.asin((r * s) / l);
  return { x, pinX, pinY, rodAngle };
}

export interface LinkBase {
  x: number;
  y: number;
  /** fixed direction of the first segment (radians) — used when no target */
  angle?: number;
  /** driven target point (e.g. the piston pin, itself a function of θ) */
  target?: { x: number; y: number };
}

export interface LinkChain {
  /** resolved chain direction (radians) */
  angle: number;
  /** joint points: [base, joint1, joint2, …, end] — length = lengths.length + 1 */
  points: Array<{ x: number; y: number }>;
  end: { x: number; y: number };
}

/** linkAngle — rigid link-chain geometry (lever + 2-bar relay in D2).
 *  Direction: atan2 towards `target` when given (θ-driven coupling), else
 *  `base.angle`. Joints lie along that direction at the given segment lengths.
 *  Pure + deterministic; the scene supplies θ-derived angles/targets.
 */
export function linkAngle(base: LinkBase, lengths: number[]): LinkChain {
  if (!base || !Number.isFinite(base.x) || !Number.isFinite(base.y)) {
    throw new Error('linkAngle: bad base');
  }
  if (!Array.isArray(lengths) || lengths.length < 1) throw new Error('linkAngle: lengths empty');
  for (const l of lengths) if (!(l > 0) || !Number.isFinite(l)) throw new Error('linkAngle: bad length');
  let angle: number;
  if (base.target) {
    angle = Math.atan2(base.target.y - base.y, base.target.x - base.x);
  } else if (Number.isFinite(base.angle as number)) {
    angle = base.angle as number;
  } else {
    throw new Error('linkAngle: needs target or angle');
  }
  const points = [{ x: base.x, y: base.y }];
  let x = base.x, y = base.y;
  for (const l of lengths) {
    x += Math.cos(angle) * l;
    y += Math.sin(angle) * l;
    points.push({ x, y });
  }
  return { angle, points, end: { x, y } };
}

/** dialNeedle — needle drive off a driven shaft (gearAngle reuse per ADR-0021).
 *  needle = −ratio·driven + phase. Kept as its own primitive so the scene's
 *  coupling registry names the dial explicitly.
 */
export function dialNeedle(driven: number, ratio: number, phase: number = 0): number {
  return gearAngle(driven, ratio, phase);
}
