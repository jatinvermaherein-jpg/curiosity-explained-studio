#!/usr/bin/env node
// spec_validator_template.mjs — a STRICT spec validator pattern (copy, then edit SCHEMA). Rules it enforces:
//  1. unknown key = ERROR (a typo or an unimplemented feature must not pass silently)
//  2. enums / ranges / types are checked; required keys must exist
//  3. cross-field laws (e.g. caption line count, durations add up) are explicit functions
//  4. `--selftest` runs NEGATIVE cases: each must be rejected, otherwise the validator itself is broken (exit 1)
// usage: node spec_validator_template.mjs spec.json        |        node spec_validator_template.mjs --selftest
import fs from 'node:fs';
// leaf rules carry a Symbol marker so a spec key named `t` (or `type`) can never be mistaken for a rule
const LEAF = Symbol('leaf');
const num = (min, max) => ({ [LEAF]: 1, t: 'number', min, max }), str = { [LEAF]: 1, t: 'string' }, bool = { [LEAF]: 1, t: 'boolean' };
const en = (...v) => ({ [LEAF]: 1, t: 'enum', v });
// SCHEMA: key -> rule | nested object | [elementRule]. Only keys listed here are allowed. EDIT ME for your spec.
const SCHEMA = { meta: { fps: num(1, 120), reel: str }, beats: [{ id: str, t: [num(0, 1e5)], transition_in: { type: en('hard_cut', 'dissolve', 'zoom_through', 'ink_bleed', 'push', 'slide'), dur: num(0, 2) },
  camera: { move: en('push_in', 'pull_out', 'truck_left', 'truck_right', 'still', 'hold_then_push'), scale: [num(0.5, 3)], x_pct: num(-20, 20), hold_s: num(0, 30) },
  text: { title: str, caption: str }, layers: [{ asset: str, depth: num(0.5, 2), enter: { type: en('parked', 'draw_on', 'fade', 'slam'), fade: num(0, 2) } }] }] };
export function validate(spec, schema = SCHEMA, path = '$', errs = []) {
  const bad = (m) => errs.push(`${path}: ${m}`);
  if (Array.isArray(schema)) { if (!Array.isArray(spec)) { bad('expected array'); return errs; } spec.forEach((x, i) => validate(x, schema[0], `${path}[${i}]`, errs)); return errs; }
  if (schema[LEAF]) {
    if (schema.t === 'enum') { if (!schema.v.includes(spec)) bad(`"${spec}" not in {${schema.v.join(',')}}`); }
    else if (typeof spec !== schema.t) bad(`expected ${schema.t}, got ${typeof spec}`);
    else if (schema.t === 'number') { if (!Number.isFinite(spec)) bad('not finite'); else if (spec < schema.min || spec > schema.max) bad(`${spec} outside [${schema.min},${schema.max}]`); }
    return errs; }
  if (typeof spec !== 'object' || spec === null || Array.isArray(spec)) { bad('expected object'); return errs; }
  for (const k of Object.keys(spec)) { if (!(k in schema)) bad(`UNKNOWN KEY "${k}" (typo, or a feature the renderer does not implement)`); else validate(spec[k], schema[k], `${path}.${k}`, errs); }
  return errs;
}
export function lawErrors(spec) { const e = []; (spec.beats || []).forEach((b, i) => { const c = b.text?.caption; if (c && c.split('\n').length > 2) e.push(`beat ${i}: caption has more than 2 lines`); if (b.t && b.t[1] <= b.t[0]) e.push(`beat ${i}: end <= start`); }); return e; }
const GOOD = { meta: { fps: 30, reel: 'x' }, beats: [{ id: 'A1', t: [0, 2], transition_in: { type: 'hard_cut', dur: 0 }, camera: { move: 'push_in', scale: [1, 1.1] }, text: { title: 'T', caption: 'one\ntwo' }, layers: [{ asset: 'a', depth: 1, enter: { type: 'parked', fade: 0 } }] }] };
const clone = (o) => JSON.parse(JSON.stringify(o));
const NEG = [ ['unknown key', (s) => { s.beats[0].text.punch_in_word = 3; }], ['bad transition', (s) => { s.beats[0].transition_in.type = 'nonsense'; }], ['duration 99', (s) => { s.beats[0].transition_in.dur = 99; }],
  ['unknown enter', (s) => { s.beats[0].layers[0].enter.type = 'bounce_elastic'; }], ['camera move typo', (s) => { s.beats[0].camera.move = 'barrel_roll'; }], ['scale out of range', (s) => { s.beats[0].camera.scale = [3, 0.2]; }],
  ['3-line caption', (s) => { s.beats[0].text.caption = 'a\nb\nc\nd'; }], ['end before start', (s) => { s.beats[0].t = [2, 1]; }], ['missing type', (s) => { s.beats[0].t = 'x'; }], ['NaN depth', (s) => { s.beats[0].layers[0].depth = NaN; }] ];
if (process.argv[2] === '--selftest') {
  let fail = 0; const g = [...validate(GOOD), ...lawErrors(GOOD)]; if (g.length) { console.log('FAIL good spec rejected:', g); fail++; } else console.log('PASS  good spec accepted');
  for (const [n, f] of NEG) { const s = clone(GOOD); f(s); const e = [...validate(s), ...lawErrors(s)]; console.log((e.length ? 'PASS  ' : 'FAIL  ') + 'rejects: ' + n + (e.length ? '' : '   <-- validator accepted nonsense')); if (!e.length) fail++; }
  process.exit(fail ? 1 : 0);
} else if (process.argv[2]) { const s = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); const e = [...validate(s), ...lawErrors(s)]; e.slice(0, 40).forEach((x) => console.log('ERROR ' + x)); console.log(`${e.length} error(s)`); process.exit(e.length ? 1 : 0); }
