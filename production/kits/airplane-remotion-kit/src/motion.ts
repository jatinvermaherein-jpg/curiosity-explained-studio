/**
 * motion.ts — the kit's curve + camera library (studio-grade motion laws).
 * Laws: entries power4.out <=0.4s · camera power2/power4 inOut · caused travel linear
 * · bounce/elastic BANNED · depth parallax: layerScale = cam^(1 + 1.15*(depth-1)).
 */
import {Easing, interpolate} from 'remotion';

export const CURVES = {
  entry: Easing.bezier(0.25, 1, 0.35, 1), // power4.out feel (no overshoot)
  cam: Easing.bezier(0.65, 0, 0.35, 1), // power2/power4 inOut feel
  camFast: Easing.bezier(0.85, 0, 0.15, 1), // power4.inOut feel
  linear: Easing.linear,
  sine: Easing.bezier(0.37, 0, 0.63, 1),
};

export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));

/** eased 0..1 ramp between two local (beat-relative) times in SECONDS */
export const ramp = (t: number, t0: number, t1: number, ease = CURVES.entry) =>
  interpolate(t, [t0, t1], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: ease,
  });

export type CameraSpec = {
  move: string;
  scale?: [number, number];
  x_pct?: number;
  ease?: unknown;
  hold_s?: number;
  push_at_word?: string;
  dur_s?: number;
};

/**
 * Camera rig — returns {camScale, camX} for a beat-local time.
 * move: push | pull | static | still | truck_left | hold_then_push
 * camX in percent of frame width (LEFT current: negative = camera trucks left).
 */
export const camera = (t: number, beatDur: number, cam: CameraSpec | undefined) => {
  if (!cam) return {camScale: 1, camX: 0};
  const [s0, s1] = cam.scale ?? [1, 1];
  const hold = cam.hold_s ?? 0;
  const moveDur = cam.dur_s ?? Math.max(0.3, beatDur - hold);
  const p = ramp(t, hold, hold + moveDur, CURVES.cam);
  let camScale = s0 + (s1 - s0) * p;
  if (cam.move === 'still') camScale = s0 + (s1 - s0) * p; // settle pair
  const camX = (cam.x_pct ?? 0) * p;
  return {camScale, camX};
};

/**
 * Depth parallax — layers with depth>1 travel/scale FASTER than the plate (focal layers).
 * plate 0.85-0.9 · mid 1.0 · FG 1.25 · macro FG 1.6 (settled arrange sets share one depth).
 */
export const parallax = (camScale: number, camX: number, depth: number) => ({
  layerScale: Math.pow(camScale, 1 + 1.15 * (depth - 1)),
  layerX: camX * (0.6 + 0.9 * depth),
});

/** story loop (cabin breathing, gauge sweep) — sine, no bounce */
export const storyLoop = (t: number, period: number, lo: number, hi: number) => {
  const phase = (t % period) / period;
  const s = 0.5 - 0.5 * Math.cos(2 * Math.PI * phase);
  return lo + (hi - lo) * s;
};
