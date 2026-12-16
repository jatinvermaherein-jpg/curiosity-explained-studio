/**
 * hydro-kernel.ts — D3 water-cycle motion kernel (pure functions only).
 * Demonstrated need: D3 demo class = fluids/particles/cause-effect (spec docs/D3-WATER-CYCLE-SPEC.md §2).
 * Determinism law: NO Math.random; all pseudo-randomness = hash01(i, seed) (stable across runs/platforms).
 * Every function: fixed inputs → fixed outputs; no state, no globals, no time source except the t argument.
 */

export interface Pt { x: number; y: number; }
export interface Particle { x: number; y: number; a: number; s: number; }
export interface Streak { x1: number; y1: number; x2: number; y2: number; a: number; }

/** Stable hash to [0,1). Integer mix (mulberry32-style final mix); pure. */
export function hash01(i: number, seed: number): number {
  let h = (Math.imul(i | 0, 0x27d4eb2d) ^ Math.imul(seed | 0, 0x165667b1)) >>> 0;
  h = Math.imul(h ^ (h >>> 15), 0x2545f491) >>> 0;
  h = (h ^ (h >>> 13)) >>> 0;
  return (h >>> 8) / 16777216; // 24-bit mantissa in [0,1)
}

/** Master loop clock: t in frames → cycle phase [0,1) over `period` frames. */
export function cycleClock(t: number, period: number): number {
  return ((t % period) + period) % period / period;
}

/** Marching phase for flow dashes/seepage: [0,1). */
export function marchPhase(t: number, speed: number): number {
  const v = t * speed;
  return ((v % 1) + 1) % 1;
}

/**
 * Evaporation particle: rises from the sea surface with sway + drift, fades in/out.
 * u = travel phase [0,1); position is a pure function of (t, i, seed).
 */
export function evapParticle(t: number, i: number, seed: number, srcX: number, baseY: number, height: number, driftX: number): Particle {
  const speed = 0.006 + 0.004 * hash01(i, seed + 11);
  const phase = hash01(i, seed + 23);
  const u = ((t * speed + phase) % 1 + 1) % 1;
  const sway = Math.sin(u * 7 + hash01(i, seed + 37) * 6.28318) * 0.05 * (0.5 + u);
  return {
    x: srcX + driftX * u * u + sway,
    y: baseY - u * height,
    a: Math.min(1, u * 5) * Math.min(1, (1 - u) * 3) * (0.55 + 0.45 * hash01(i, seed + 41)),
    s: 0.010 + 0.016 * u + 0.008 * hash01(i, seed + 53),
  };
}

/**
 * Rain streak: falls from cloud base to ground with wind tilt; loops with per-drop phase.
 */
export function rainStreak(t: number, i: number, seed: number, x0: number, yTop: number, yBottom: number, tilt: number): Streak {
  const speed = 0.016 + 0.010 * hash01(i, seed + 7);
  const phase = hash01(i, seed + 13);
  const span = yTop - yBottom;
  const u = ((t * speed + phase) % 1 + 1) % 1;
  const headY = yTop - u * span;
  const len = 0.05 + 0.05 * hash01(i, seed + 17);
  const dx = tilt * (u * span + len);
  return {
    x1: x0 + dx, y1: headY,
    x2: x0 + tilt * (u * span + len + span * 0.0), y2: headY + len,
    a: Math.min(1, u * 6) * Math.min(1, (1 - u) * 6) * (0.5 + 0.5 * hash01(i, seed + 19)),
  };
}

/** Sea swell: sum of sines; harmonics = [amp, k, omega, phase] tuples. */
export function waveY(x: number, t: number, harmonics: Array<[number, number, number, number]>): number {
  let y = 0;
  for (const [amp, k, om, ph] of harmonics) y += amp * Math.sin(k * x + om * t + ph);
  return y;
}

/** Cloud puff: slow drift + radius breathe; alpha rises/falls with puff age. */
export function cloudPuff(t: number, i: number, seed: number, cx: number, cy: number): Particle {
  const w = 0.004 + 0.003 * hash01(i, seed + 29);
  const ph = hash01(i, seed + 31) * 6.28318;
  const breathe = 1 + 0.10 * Math.sin(t * w * 6.28318 + ph);
  return {
    x: cx + 0.16 * Math.sin(t * w * 2.1 + ph),
    y: cy + 0.05 * Math.sin(t * w * 1.3 + ph * 1.7),
    a: 0.72 + 0.28 * Math.sin(t * w * 4.2 + ph),
    s: breathe,
  };
}

/** Snow glitter alpha twinkle. */
export function snowGlitter(t: number, i: number, seed: number): number {
  const w = 0.02 + 0.02 * hash01(i, seed + 43);
  const ph = hash01(i, seed + 47) * 6.28318;
  return 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * w * 6.28318 + ph));
}

/** Melt droplet sliding down the snowline: returns position + fade. */
export function meltDrop(t: number, i: number, seed: number, x0: number, y0: number, len: number): Particle {
  const speed = 0.008 + 0.006 * hash01(i, seed + 59);
  const phase = hash01(i, seed + 61);
  const u = ((t * speed + phase) % 1 + 1) % 1;
  const sway = Math.sin(u * 5 + hash01(i, seed + 67) * 6.28318) * 0.02;
  return {
    x: x0 + sway + u * 0.06 * (hash01(i, seed + 71) - 0.5),
    y: y0 - u * len,
    a: Math.min(1, u * 8) * Math.min(1, (1 - u) * 2),
    s: 1,
  };
}

/** Groundwater seep dot marching along the sub-surface path x0→x1 at depth y. */
export function seepDot(t: number, i: number, seed: number, x0: number, x1: number, y: number): Particle {
  const speed = 0.004 + 0.003 * hash01(i, seed + 73);
  const phase = hash01(i, seed + 79);
  const u = ((t * speed + phase) % 1 + 1) % 1;
  return {
    x: x0 + (x1 - x0) * u,
    y: y + 0.012 * Math.sin(u * 9 + hash01(i, seed + 83) * 6.28318),
    a: Math.min(1, u * 6) * Math.min(1, (1 - u) * 6) * 0.75,
    s: 1,
  };
}

/** Sun ray length shimmer (drawn as radial lines). */
export function sunRayLen(t: number, i: number, seed: number, base: number): number {
  const w = 0.01 + 0.01 * hash01(i, seed + 89);
  const ph = hash01(i, seed + 97) * 6.28318;
  return base * (1 + 0.18 * Math.sin(t * w * 6.28318 + ph));
}

/** Heat-shimmer horizontal offset above the sea horizon. */
export function shimmerX(t: number, i: number, seed: number, amp: number): number {
  const w = 0.03 + 0.02 * hash01(i, seed + 101);
  const ph = hash01(i, seed + 103) * 6.28318;
  return amp * Math.sin(t * w * 6.28318 + ph + i * 1.7);
}

/** Tide swash: beach waterline advance/recede (world units). */
export function tideX(t: number, period: number, amp: number): number {
  return amp * Math.sin((t / period) * 6.28318);
}

/** River dash position along path param u with marching phase. Returns dash head phase. */
export function riverDash(u: number, t: number, speed: number, nDashes: number): number {
  return ((u * nDashes - t * speed) % 1 + 1) % 1;
}
