#!/usr/bin/env node
/**
 * spec-negative-test.mjs — MK-2 acceptance: the validator must REJECT bad specs.
 * Mutates a copy of motion-spec.json into known-bad variants and asserts spec-tool
 * exits 1 with the expected error classes; asserts the pristine spec exits 0.
 * Usage: node tools/spec-negative-test.mjs
 */
import {execSync} from 'node:child_process';
import {mkdtempSync, mkdirSync, readFileSync, writeFileSync, cpSync, symlinkSync, rmSync} from 'node:fs';
import {join, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {tmpdir} from 'node:os';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const tool = join(root, 'tools', 'spec-tool.mjs');
const good = JSON.parse(readFileSync(join(root, 'motion-spec.json'), 'utf8'));
const vo = readFileSync(join(root, 'vo-words.json'), 'utf8');

let pass = 0, fail = 0;
const runCase = (name, mutate, expectErrs) => {
  const dir = mkdtempSync(join(tmpdir(), 'spec-neg-'));
  mkdirSync(join(dir, 'tools'));
  cpSync(tool, join(dir, 'tools', 'spec-tool.mjs'));
  writeFileSync(join(dir, 'vo-words.json'), vo);
  symlinkSync(join(root, 'public'), join(dir, 'public'));
  const spec = JSON.parse(JSON.stringify(good));
  mutate(spec);
  writeFileSync(join(dir, 'motion-spec.json'), JSON.stringify(spec));
  let out = '', code = 0;
  try { out = execSync(`node ${join(dir, 'tools', 'spec-tool.mjs')}`, {encoding: 'utf8'}); }
  catch (e) { out = String(e.stdout ?? '') + String(e.stderr ?? ''); code = e.status ?? 1; }
  rmSync(dir, {recursive: true, force: true});
  const ok = code === 1 && expectErrs.every((re) => re.test(out));
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${name}`);
  if (!ok) { fail++; console.log('   exit', code, '\n', out.split('\n').slice(0, 6).join('\n')); }
  else pass++;
};

// pristine must pass
{
  let code = 0;
  try { execSync(`node ${tool}`, {stdio: 'pipe'}); } catch (e) { code = e.status ?? 1; }
  const ok = code === 0;
  console.log(`${ok ? 'PASS' : 'FAIL'}  pristine spec validates clean`);
  ok ? pass++ : fail++;
}

runCase('unknown transition type rejected',
  (s) => { s.beats[1].transition_in = {type: 'nonsense', dur: 99}; },
  [/unknown transition "nonsense"/, /transition dur 99 outside/]);
runCase('ghost grammar key rejected (text.punch_in_word)',
  (s) => { s.beats[0].text.punch_in_word = 'x'; },
  [/unknown key "punch_in_word"/]);
runCase('ghost camera key rejected (ease)',
  (s) => { s.beats[0].camera.ease = 'linear'; },
  [/unknown key "ease"/]);
runCase('unknown enter type rejected',
  (s) => { s.beats[0].layers[0].enter = {type: 'bounce_elastic'}; },
  [/unknown enter type "bounce_elastic"/]);
runCase('caption >85 chars rejected',
  (s) => { s.beats[0].text.caption = 'x'.repeat(90); },
  [/caption 90 chars > 85/]);
runCase('missing asset rejected (MK-4)',
  (s) => { s.beats[0].layers.push({asset: 'no-such-sprite', depth: 1.2}); },
  [/missing assets referenced by spec: no-such-sprite/]);
runCase('overscan violation rejected',
  (s) => { const b = s.beats.find((x) => x.camera); b.camera = {move: 'truck_left', scale: [1, 1], x_pct: 8}; },
  [/overscan FAIL/]);
runCase('two arrange actions in one beat rejected',
  (s) => {
    const b = s.beats.find((x) => x.layers.some((l) => String(l.enter?.type ?? '').startsWith('arrange'))) ?? s.beats[0];
    b.layers.push({asset: 'cloud-1', depth: 1.2, enter: {type: 'arrange_in', t: [7, 7.4]}});
    b.layers.push({asset: 'cloud-2', depth: 1.2, enter: {type: 'arrange_out', t: [7.2, 7.6]}});
  },
  [/separate arrange actions/]);

console.log(`== negative tests: ${pass} pass, ${fail} fail ==`);
process.exit(fail ? 1 : 0);
