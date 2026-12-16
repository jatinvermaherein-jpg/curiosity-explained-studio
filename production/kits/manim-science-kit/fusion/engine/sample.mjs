/**
 * fusion/engine/sample.mjs — GSAP keyframe-channel sampler (engine core, v2).
 * Pure f(t): every channel is a sorted key list; the left key's ease shapes the
 * segment into the next key. GSAP supplies the easing language (parseEase);
 * sampling never touches DOM → byte-deterministic in Remotion's headless pass.
 *
 * GSAP = in-project dependency only (kit-local vendor, proprietary/no-charge,
 * NEVER redistributed — docs/EXTERNAL-RESOURCE-REGISTER.md A2 addendum).
 */
import {gsap} from '../vendor/gsap-pkg/dist/gsap.js';

const easeCache = new Map();
export function easeFn(name) {
  if (!name || name === 'none' || name === 'linear') return (p) => p;
  if (!easeCache.has(name)) {
    const fn = gsap.parseEase(name);
    if (!fn) throw new Error('unknown ease: ' + name);
    easeCache.set(name, fn);
  }
  return easeCache.get(name);
}

/** Sample one channel: keys = [{t, v, ease}] sorted ascending. */
export function sampleChannel(keys, t) {
  if (t <= keys[0].t) return keys[0].v;
  const last = keys[keys.length - 1];
  if (t >= last.t) return last.v;
  for (let i = 0; i < keys.length - 1; i++) {
    const a = keys[i], b = keys[i + 1];
    if (t >= a.t && t < b.t) {
      const p = (t - a.t) / (b.t - a.t);
      return a.v + (b.v - a.v) * easeFn(a.ease)(p);
    }
  }
  return last.v;
}

/** Sample all channels at time t (seconds) → {channelId: value}. */
export function sampleAll(channels, t) {
  const out = {};
  for (const ch of channels) out[ch.id] = sampleChannel(ch.keys, t);
  return out;
}

/** Sample the engine spec beatmap. */
export function sampleProgram(spec, t) {
  return sampleAll(spec.channels, t);
}

/** Group flat sampler output: {cam_s1: {z:.., x:.., y:..}, ann_s1: {draw:..}, ...} */
export function groupSample(st) {
  const out = {};
  for (const [k, v] of Object.entries(st)) {
    const i = k.lastIndexOf('.');
    if (i < 0) { out[k] = v; continue; }
    const head = k.slice(0, i), tail = k.slice(i + 1);
    (out[head] ??= {})[tail] = v;
  }
  return out;
}

export default {easeFn, sampleChannel, sampleAll, sampleProgram, groupSample};
