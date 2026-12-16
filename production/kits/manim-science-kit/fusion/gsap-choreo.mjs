/**
 * fusion/gsap-choreo.mjs — GSAP-eased choreography module (engine layer)
 * Ultra-advanced hybrid engine: A4 ManimCE (scientific core) + GSAP (web easing
 * language) + Remotion (journal dressing / assembly) + skills canon (timing law).
 *
 * GSAP is an IN-PROJECT runtime dependency only (kit-local vendor/, webpack
 * alias). License: proprietary / no-charge. NEVER redistributed, never republished,
 * never shipped as a standalone deliverable. See docs/EXTERNAL-RESOURCE-REGISTER.md.
 *
 * These helpers are pure (no DOM): Remotion consumes them frame-by-frame via
 * timeline sampling; the pixi bench / web previews consume them via gsap.to().
 */
import gsap from 'gsap';

// ── timing canon (from motion skills synthesis: playwright/cinematic + RC polish) ──
export const CANON = {
  entry:    { dur: 0.55, ease: 'power2.out' },   // 0.5–1.2 s entries
  exit:     { dur: 0.40, ease: 'power2.in'  },
  focal:    { dur: 0.65, ease: 'back.out(1.4)' },
  sweep:    { dur: 0.90, ease: 'expo.out'   },   // label sweeps (docx/pptx canon)
  stagger:  0.07,                                 // 0.04–0.12 s
  loopHold: 0.6,                                  // never-fully-stops law
};

// ── eased scalar sampler: GSAP timeline → f(t) pure function ─────────────────
/** Sample a GSAP tween's eased progress at time t (seconds) without a DOM. */
export function easedAt(dur, ease, t) {
  const state = { p: 0 };
  const tw = gsap.to(state, { p: 1, duration: dur, ease, paused: true });
  tw.totalTime(Math.min(Math.max(t, 0), dur));
  tw.kill();
  return state.p;
}

/** Staggered progress of item i inside a group (0..1 each), canon stagger. */
export function staggerProgress(i, dur, ease, t, stagger = CANON.stagger) {
  return easedAt(dur, ease, t - i * stagger);
}

// ── choreography spec → per-frame plan (the engine's choreo ABI) ────────────
/**
 * @param {Array<{id,kind,start,dur,ease,from,to}>} steps  beat sheet
 * @param {number} t seconds
 * @returns {Record<string, any>} id → interpolated value (number | {x,y,s,op})
 */
export function framePlan(steps, t) {
  const out = {};
  for (const s of steps) {
    const p = easedAt(s.dur, s.ease || CANON.entry.ease, t - s.start);
    if (typeof s.from === 'number') out[s.id] = s.from + (s.to - s.from) * p;
    else {
      out[s.id] = {};
      for (const k of Object.keys(s.from)) out[s.id][k] = s.from[k] + (s.to[k] - s.from[k]) * p;
    }
  }
  return out;
}

// ── manim handoff: segment beat sheet (used by the Remotion dressing) ───────
export const S1_GEAR_BEATS = [
  { id: 'plate',  kind: 'fadeIn',  start: 0.0,  dur: 0.6,  ease: 'power2.out', from: {op:0,s:0.96}, to: {op:1,s:1} },
  { id: 'labels', kind: 'sweep',   start: 0.6,  dur: 0.9,  ease: 'expo.out',   from: 0, to: 1 },
  { id: 'gears',  kind: 'spin',    start: 1.2,  dur: 2.6,  ease: 'none',       from: 0, to: 1 },
  { id: 'spark',  kind: 'focal',   start: 3.8,  dur: 0.65, ease: 'back.out(1.4)', from: {s:1,op:1}, to: {s:2.2,op:0} },
  { id: 'spec',   kind: 'rise',    start: 4.5,  dur: 0.5,  ease: 'power2.out', from: {y:0.35,op:0}, to: {y:0,op:1} },
];

export default { CANON, easedAt, staggerProgress, framePlan, S1_GEAR_BEATS };
