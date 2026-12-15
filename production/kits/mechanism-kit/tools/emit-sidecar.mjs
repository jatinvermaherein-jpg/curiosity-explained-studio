#!/usr/bin/env node
/**
 * emit-sidecar.mjs — MK-5b kit side: emit segments.json per
 * docs/REELFORGE-REMOTION-CONTRACT.md §1 after a segmented render.
 * Usage: node tools/emit-sidecar.mjs <segmentsDir> <totalFrames> <voWav> [outFile]
 * Fails loudly (exit 1) on naming/range/hash problems.
 */
import {readFileSync, writeFileSync, readdirSync, statSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {join} from 'node:path';

const [dir, totalArg, vo, outFile, manifestArg, kitArg] = process.argv.slice(2);
if (!dir || !totalArg || !vo) { console.error('usage: emit-sidecar <segmentsDir> <totalFrames> <voWav> [outFile] [manifest] [kit]'); process.exit(2); }
const total = Number(totalArg);
const sha = (p) => createHash('sha256').update(readFileSync(p)).digest('hex');

const files = readdirSync(dir).filter((f) => /^seg-\d+-\d+\.mp4$/.test(f)).sort((a, b) => {
  const na = a.match(/\d+/g).map(Number), nb = b.match(/\d+/g).map(Number);
  return na[0] - nb[0] || na[1] - nb[1];
});
if (!files.length) { console.error('E MIT: no seg-<from>-<to>.mp4 files in', dir); process.exit(1); }
const segments = files.map((f) => {
  const [from, to] = f.match(/\d+/g).map(Number);
  return {file: f, from, to, sha256: sha(join(dir, f)), bytes: statSync(join(dir, f)).size};
});
// range tiling check
let cursor = 0;
for (const s of segments) {
  if (s.from !== cursor) { console.error(`EMIT FAIL: gap/overlap at ${s.file} (expected from=${cursor})`); process.exit(1); }
  cursor = s.to;
}
if (cursor !== total) { console.error(`EMIT FAIL: segments cover ${cursor} frames, expected ${total}`); process.exit(1); }

const sidecar = {
  contract: 'reelforge-remotion/1',
  specHash: sha(manifestArg ?? join(dir, '..', 'd1-manifest.json')).slice(0, 16),
  kit: kitArg ?? 'antique-book-kit',
  kitVersion: '0.1.0',
  size: [1080, 1920], fps: 30, pix_fmt: 'yuv420p',
  voSha256: sha(vo),
  totalFrames: total,
  segments,
};
const out = outFile || join(dir, 'segments.json');
writeFileSync(out, JSON.stringify(sidecar, null, 1));
console.log('sidecar written:', out, `(${segments.length} segments, ${total} frames)`);
