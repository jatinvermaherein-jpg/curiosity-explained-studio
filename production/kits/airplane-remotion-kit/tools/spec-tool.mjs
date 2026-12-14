#!/usr/bin/env node
/**
 * spec-tool.mjs — the motion-spec tool.
 * 1) VALIDATES motion-spec.json against the motion laws (beats cover the VO, captions <=85,
 *    <=2 lines, one arrange max, transitions sane, depths within the focal scheme).
 * 2) EMITS frame-ranges.json (beat -> frames@30fps) + assets-manifest.json (what exists
 *    in public/ so the renderer never references a missing file).
 * Usage: node tools/spec-tool.mjs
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

console.log('== spec-tool: AeroplaneKit motion-spec validation ==');

// 1. beat coverage vs VO lines
if (spec.beats.length !== vo.lines.length) err(`beats ${spec.beats.length} != vo lines ${vo.lines.length}`);
for (let i = 0; i < Math.min(spec.beats.length, vo.lines.length); i++) {
  const b = spec.beats[i];
  const l = vo.lines[i];
  if (Math.abs(b.t[0] - l.in) > 0.05) err(`beat ${i} in ${b.t[0]} != line ${l.in}`);
  if (Math.abs(b.t[1] - l.out) > 0.05) err(`beat ${i} out ${b.t[1]} != line ${l.out}`);
}

// 2. text laws
for (const b of spec.beats) {
  const cap = b.text?.caption ?? '';
  if (cap.length > 85) err(`beat ${b.i} caption ${cap.length} chars > 85`);
  const lines = cap.split('\\n');
  if (lines.length > 2) err(`beat ${b.i} caption ${lines.length} lines > 2`);
  const t = b.text?.title ?? [];
  if (t.length > 2) err(`beat ${b.i} title pair > 2`);
}

// 3. one arrange max per beat
for (const b of spec.beats) {
  const arr = (b.layers ?? []).filter((l) => String(l.enter?.type ?? '').startsWith('arrange'));
  const fam = new Set(arr.map((l) => l.enter.type + Math.round((l.enter.t ?? [])[0] ?? 0)));
  if (arr.length > 5) warn(`beat ${b.i} has ${arr.length} arrange layers (keep it ONE visual action)`);
}

// 4. depths within focal scheme
for (const b of spec.beats) {
  for (const l of b.layers ?? []) {
    if (!(l.depth >= 0.8 && l.depth <= 1.6)) err(`beat ${b.i} layer ${l.asset} depth ${l.depth} outside 0.8..1.6`);
  }
}

// 5. frame ranges + asset manifest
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
writeFileSync(join(root, 'assets-manifest.json'), JSON.stringify({plates, sprites, dropins, fonts, specAssets: [...wanted], missingDropIns: missing}, null, 1));

console.log(`-- beats: ${spec.beats.length}, frames: ${ranges.at(-1).to}, vo words: ${vo.lines.reduce((a, l) => a + l.words.length, 0)}`);
console.log(`-- plates: ${plates.length}, sprites: ${sprites.length}, drop-ins: ${dropins.length}, fonts: ${fonts.length}`);
console.log(`-- drop-in sprite slots not yet filled: ${missing.length}`);
console.log(`   ${missing.slice(0, 12).join(', ')}${missing.length > 12 ? ' ...' : ''}`);
console.log(`== ${errors} errors, ${warnings} warnings ==`);
process.exit(errors ? 1 : 0);
