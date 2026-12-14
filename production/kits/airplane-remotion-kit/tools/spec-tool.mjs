#!/usr/bin/env node
/**
 * spec-tool.mjs — the motion-spec tool (MK-2 hardened, 2026-12-14).
 * 1) VALIDATES motion-spec.json against the motion laws: beats cover the VO, captions <=85
 *    chars / <=2 lines, ONE arrange per beat, transitions/enter/camera values STRICTLY from
 *    the supported grammar (MK-3: unimplemented fields are DELETED from the grammar and
 *    rejected — ADR-0017), assets + required fonts must exist (MK-4: no silent placeholders),
 *    plate overscan assertion |layerX%| <= (layerScale-1)*50 (lane-1 finding 5).
 * 2) EMITS frame-ranges.json + assets-manifest.json.
 * Usage: node tools/spec-tool.mjs   (kit-root context: ../motion-spec.json + ../vo-words.json)
 * Exit 1 on any error. Negative tests: tools/spec-negative-test.mjs.
 */
import {readFileSync, writeFileSync, readdirSync, existsSync} from 'node:fs';
import {join, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const spec = JSON.parse(readFileSync(join(root, 'motion-spec.json'), 'utf8'));
const vo = JSON.parse(readFileSync(join(root, 'vo-words.json'), 'utf8'));

let errors = 0;
let warnings = 0;
const err = (m) => { console.log('  ERROR', m); errors++; };
const warn = (m) => { console.log('  WARN ', m); warnings++; };

// ---- MK-3 supported grammar (what the renderer ACTUALLY reads — Video.tsx/motion.ts) ----
const TRANSITIONS = new Set(['zoom_through', 'push', 'slide', 'ink_bleed', 'crossfade', 'hard_cut']);
const TRANSITION_KEYS = new Set(['type', 'dur', 'inverse_bookend', 'direction']);
const ENTER_TYPES = new Set(['parked', 'story_loop', 'caused_grow', 'caused_shrink', 'caused_fall',
  'caused_fly', 'caused_light_sweep', 'caused_inflate_burst', 'draw_on', 'arrange_in', 'arrange_out',
  'staged_text', 'overlay_window']);
const ENTER_KEYS = new Set(['type', 't', 'fade', 'rot_deg', 'period_s', 'scale', 'inflate_scale',
  'inflate_t', 'burst_t', 'burst_fade', 'burst_scale', 'steps', 'dur', 'note']);
const CAMERA_MOVES = new Set(['push', 'pull', 'static', 'still', 'truck_left', 'hold_then_push']);
const CAMERA_KEYS = new Set(['move', 'scale', 'x_pct', 'hold_s', 'dur_s']);
const BEAT_KEYS = new Set(['i', 'id', 't', 'transition_in', 'camera', 'layers', 'text']);
const LAYER_KEYS = new Set(['asset', 'depth', 'pos', 'enter', 'note']);
const TEXT_KEYS = new Set(['title', 'caption']);
const REQUIRED_FONTS = ['Anton-Regular.ttf', 'DMSerifDisplay-Regular.ttf', 'DMSerifDisplay-Italic.ttf',
  'Caveat.ttf', 'STIXTwoMath-Regular.ttf'];

console.log('== spec-tool: AeroplaneKit motion-spec validation (MK-2 hardened) ==');

const checkKeys = (obj, allowed, where) => {
  for (const k of Object.keys(obj)) if (!allowed.has(k)) err(`${where}: unknown key "${k}" (not in supported grammar — ADR-0017)`);
};

// 1. beat coverage vs VO lines
if (spec.beats.length !== vo.lines.length) err(`beats ${spec.beats.length} != vo lines ${vo.lines.length}`);
for (let i = 0; i < Math.min(spec.beats.length, vo.lines.length); i++) {
  const b = spec.beats[i];
  const l = vo.lines[i];
  if (Math.abs(b.t[0] - l.in) > 0.05) err(`beat ${i} in ${b.t[0]} != line ${l.in}`);
  if (Math.abs(b.t[1] - l.out) > 0.05) err(`beat ${i} out ${b.t[1]} != line ${l.out}`);
}

// 2. text laws (real newline split — was a literal backslash-n, lane-1 finding 2) + strict keys
for (const b of spec.beats) {
  checkKeys(b, BEAT_KEYS, `beat ${b.i}`);
  checkKeys(b.text ?? {}, TEXT_KEYS, `beat ${b.i} text`);
  const cap = b.text?.caption ?? '';
  if (cap.length > 85) err(`beat ${b.i} caption ${cap.length} chars > 85`);
  const lines = cap.split('\n');
  if (lines.length > 2) err(`beat ${b.i} caption ${lines.length} lines > 2`);
  const t = b.text?.title ?? [];
  if (t.length > 2) err(`beat ${b.i} title pair > 2`);
}

// 3. ONE arrange ACTION per beat: one ARRIVAL cluster (arrange_in/arrange_out starts within
//    0.6 s = one visual action — a staged swap's departures belong to its arrival).
//    Two separate arrival clusters in one beat = two competing rearrangements = ERROR.
for (const b of spec.beats) {
  const arr = (b.layers ?? []).filter((l) => String(l.enter?.type ?? '').startsWith('arrange'));
  const starts = [...new Set(arr.map((l) => Math.round(((l.enter.t ?? [])[0] ?? 0) * 10) / 10))].sort((a, c) => a - c);
  const clusters = [];
  for (const t of starts) {
    if (clusters.length && t - clusters.at(-1)[0] <= 0.6) clusters.at(-1).push(t);
    else clusters.push([t]);
  }
  if (clusters.length > 1) err(`beat ${b.i} has ${clusters.length} separate arrange actions (starts ${starts.join(', ')}) — ONE visual action max`);
  if (arr.length > 5) warn(`beat ${b.i} has ${arr.length} arrange layers (keep it ONE visual action)`);
}

// 4. depths within focal scheme + layer/enter strict grammar
for (const b of spec.beats) {
  for (const l of b.layers ?? []) {
    if (!(l.depth >= 0.8 && l.depth <= 1.6)) err(`beat ${b.i} layer ${l.asset} depth ${l.depth} outside 0.8..1.6`);
    checkKeys(l, LAYER_KEYS, `beat ${b.i} layer ${l.asset}`);
    const e = l.enter ?? {type: 'parked'};
    if (!ENTER_TYPES.has(e.type)) err(`beat ${b.i} layer ${l.asset}: unknown enter type "${e.type}"`);
    checkKeys(e, ENTER_KEYS, `beat ${b.i} layer ${l.asset} enter`);
    if (e.ease !== undefined) err(`beat ${b.i} layer ${l.asset}: enter.ease is NOT implemented (ADR-0017)`);
  }
  // transitions
  const tr = b.transition_in;
  if (tr) {
    if (!TRANSITIONS.has(tr.type)) err(`beat ${b.i}: unknown transition "${tr.type}"`);
    checkKeys(tr, TRANSITION_KEYS, `beat ${b.i} transition_in`);
    const d = tr.dur ?? 0.4;
    if (!(d > 0 && d <= 2)) err(`beat ${b.i}: transition dur ${d} outside (0, 2]`);
  }
  // camera
  const cam = b.camera;
  if (cam) {
    if (!CAMERA_MOVES.has(cam.move)) err(`beat ${b.i}: unknown camera move "${cam.move}"`);
    checkKeys(cam, CAMERA_KEYS, `beat ${b.i} camera`);
  }
  // overscan assertion (lane-1 finding 5): plate edge must never show
  for (const l of b.layers ?? []) {
    if (!String(l.asset).startsWith('plate-') || !cam) continue;
    const [s0, s1] = cam.scale ?? [1, 1];
    const layerX = Math.abs((cam.x_pct ?? 0) * (0.6 + 0.9 * l.depth));
    const layerScaleEnd = Math.pow(Math.max(s0, s1), 1 + 1.15 * (l.depth - 1));
    const reserve = (layerScaleEnd - 1) * 50;
    if (layerX > reserve + 0.01) err(`beat ${b.i} plate ${l.asset}: overscan FAIL — |layerX| ${layerX.toFixed(2)}% > reserve ${reserve.toFixed(2)}% (truck with too little scale; raise end scale or cut x_pct)`);
  }
}

// 5. frame ranges + asset manifest (missing assets = ERROR now, MK-4)
const ranges = spec.beats.map((b) => ({
  id: b.id, i: b.i,
  from: Math.round(b.t[0] * 30),
  to: Math.round(b.t[1] * 30),
  dur_s: +(b.t[1] - b.t[0]).toFixed(3),
}));
writeFileSync(join(root, 'frame-ranges.json'), JSON.stringify(ranges, null, 1));

const pub = join(root, 'public');
const plates = existsSync(join(pub, 'plates')) ? readdirSync(join(pub, 'plates')) : [];
const sprites = existsSync(join(pub, 'sprites')) ? readdirSync(join(pub, 'sprites')) : [];
const dropins = existsSync(join(pub, 'drop-ins')) ? readdirSync(join(pub, 'drop-ins')) : [];
const fonts = existsSync(join(pub, 'fonts')) ? readdirSync(join(pub, 'fonts')) : [];
const wanted = new Set();
for (const b of spec.beats) for (const l of b.layers ?? []) wanted.add(l.asset);
const missing = [...wanted].filter((a) => !a.startsWith('plate-') && !plates.includes(a + '.png') && !sprites.includes(a + '.png') && !dropins.includes(a + '.png'));
if (missing.length) err(`missing assets referenced by spec: ${missing.join(', ')} (MK-4: no silent placeholders)`);
for (const f of REQUIRED_FONTS) if (!fonts.includes(f)) err(`required font missing from public/fonts: ${f}`);
writeFileSync(join(root, 'assets-manifest.json'), JSON.stringify({plates, sprites, dropins, fonts, specAssets: [...wanted], missingDropIns: missing}, null, 1));

console.log(`-- beats: ${spec.beats.length}, frames: ${ranges.at(-1).to}, vo words: ${vo.lines.reduce((a, l) => a + l.words.length, 0)}`);
console.log(`-- plates: ${plates.length}, sprites: ${sprites.length}, drop-ins: ${dropins.length}, fonts: ${fonts.length}`);
console.log(`== ${errors} errors, ${warnings} warnings ==`);
process.exit(errors ? 1 : 0);
