#!/usr/bin/env node
/**
 * layer-check.mjs — validate a LAYER PACKET (STUDIO-LOOK contract §2.2).
 * Checks: schema fields, frame files exist + count, PNG size matches `size`,
 * 4 px transparent safety border (every border pixel alpha == 0), alpha mode
 * label, re-computed output_sha256 matches. Pure Node (zlib PNG decode of
 * 8-bit RGBA/RGB non-interlaced PNGs — the only form the producers emit).
 * usage: node layer-check.mjs <layer.json> [--strict]
 * exit 0 = packet accepted, 1 = any check failed (list printed).
 */
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import crypto from 'node:crypto';

const [jsonPath] = process.argv.slice(2);
const strict = process.argv.includes('--strict');
if (!jsonPath) { console.error('usage: node layer-check.mjs <layer.json> [--strict]'); process.exit(1); }
const fails = [], oks = [];
const fail = (m) => fails.push(m), ok = (m) => oks.push(m);

const p = JSON.parse(fs.readFileSync(jsonPath, 'utf8'));
const req = ['layer_version', 'id', 'producer', 'kind', 'fps', 'frames', 'size', 'alpha', 'anchor_px', 'safe_px', 'output_sha256'];

// ---- STEP 2b: SCORE mode — validate scored TYPE layers (kind:"type") ----
if (Array.isArray(p.layers)) {
  const PINNED = new Set(['LilitaOne-Regular.ttf', 'Manrope.ttf']);
  const frame = Array.isArray(p.size) ? p.size : [1920, 1080];
  const beatMap = {};
  for (const b of (p.beats || [])) beatMap[b.id] = b;
  for (const L of p.layers) {
    const where = `type layer ${L.id || '?'}`;
    if (L.kind !== 'type') { fail(`${where}: unknown kind ${L.kind} (scored layers must be kind "type")`); continue; }
    if ('hatch' in L || 'hatch_mode' in L || 'hatch_px' in L || (L.motion && 'hatch' in L.motion))
      fail(`${where}: type is NEVER hatched (hatch keys present)`);
    if (!PINNED.has(L.font)) fail(`${where}: font not pinned: ${L.font}`);
    const b = beatMap[L.beat];
    if (!b) fail(`${where}: unknown beat ${L.beat}`);
    else {
      const chk = (o, name) => {
        if (!o) return;
        if (!(o.u >= 0) || o.u + o.dur > 1.0 + 1e-9) fail(`${where}: ${name} outside beat (u=${o.u} dur=${o.dur})`);
      };
      chk(L.in, 'in'); chk(L.out, 'out');
    }
    // box inside frame with >=24 px margin at max camera scale for the layer depth
    const d = L.motion?.depth ?? L.depth ?? 1.25;
    const beatMax = b?.camera ? Math.max(Math.abs(b.camera.from?.[0] ?? 1), Math.abs(b.camera.to?.[0] ?? 1)) : null;
    const sUse = L.check_scale ?? beatMax ?? p.camera_scale_max ?? 1.3;
    const sD = Math.pow(sUse, 1 + 1.15 * (d - 1));
    const cx = frame[0] / 2, cy = frame[1] / 2;
    const [x, y, w, h] = L.box;
    const x0 = cx + (x - cx) * sD, y0 = cy + (y - cy) * sD;
    const x1 = cx + (x + w - cx) * sD, y1 = cy + (y + h - cy) * sD;
    if (x0 < 24 || y0 < 24 || x1 > frame[0] - 24 || y1 > frame[1] - 24)
      fail(`${where}: box out of frame at max scale ${sUse} (depth ${d}) [${x0.toFixed(0)},${y0.toFixed(0)}..${x1.toFixed(0)},${y1.toFixed(0)}]`);
  }
  ok(`score layers present (${p.layers.length}); frame ${frame[0]}x${frame[1]}`);
  for (const m of oks) console.log('PASS ' + m);
  for (const m of fails) console.log('FAIL ' + m);
  console.log(fails.length ? `SCORE REJECTED (${fails.length} fail)` : 'SCORE OK');
  process.exit(fails.length ? 1 : 0);
}

for (const k of req) if (!(k in p)) fail(`missing field: ${k}`);
if (p.layer_version !== 1) fail(`layer_version must be 1, got ${p.layer_version}`);
if (!['straight', 'premultiplied'].includes(p.alpha)) fail(`alpha must be straight|premultiplied, got ${p.alpha}`);
if (!Array.isArray(p.size) || p.size.length !== 2) fail('size must be [w,h]');
if (!Array.isArray(p.anchor_px) || p.anchor_px.length !== 2) fail('anchor_px must be [x,y]');
if (!(p.safe_px >= 4)) fail(`safe_px must be >= 4, got ${p.safe_px}`);
if (p.kind !== 'png-sequence' && p.kind !== 'png-still') fail(`kind must be png-sequence|png-still, got ${p.kind}`);
if (oks.length + fails.length) ok(`schema fields present (${req.length})`);

// ---- PNG decode (8-bit, colour type 6=RGBA or 2=RGB, non-interlaced) ----
function decodePNG(buf) {
  if (buf.readUInt32BE(0) !== 0x89504e47) throw new Error('not a PNG');
  let o = 8, w = 0, h = 0, bd = 0, ct = 0, idat = [];
  while (o < buf.length) {
    const len = buf.readUInt32BE(o), type = buf.toString('ascii', o + 4, o + 8);
    const data = buf.subarray(o + 8, o + 8 + len);
    if (type === 'IHDR') { w = data.readUInt32BE(0); h = data.readUInt32BE(4); bd = data[8]; ct = data[9]; }
    else if (type === 'IDAT') idat.push(data);
    else if (type === 'IEND') break;
    o += 12 + len;
  }
  if (bd !== 8 || (ct !== 6 && ct !== 2)) throw new Error(`unsupported PNG bd=${bd} ct=${ct} (need 8-bit RGBA/RGB)`);
  const bpp = ct === 6 ? 4 : 3, raw = zlib.inflateSync(Buffer.concat(idat));
  const stride = w * bpp, pix = Buffer.alloc(h * stride);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (stride + 1)], row = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1));
    const cur = pix.subarray(y * stride, (y + 1) * stride);
    for (let x = 0; x < stride; x++) {
      const a = x >= bpp ? cur[x - bpp] : 0, b = y > 0 ? pix[(y - 1) * stride + x] : 0, c = (x >= bpp && y > 0) ? pix[(y - 1) * stride + x - bpp] : 0;
      let v = row[x];
      if (f === 1) v += a; else if (f === 2) v += b; else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) { const pp = a + b - c, pa = Math.abs(pp - a), pb = Math.abs(pp - b), pc = Math.abs(pp - c); v += (pa <= pb && pa <= pc) ? a : (pb <= pc ? b : c); }
      cur[x] = v & 0xff;
    }
  }
  return { w, h, bpp, pix };
}

// ---- frame paths from pattern ----
const base = path.dirname(jsonPath);
const frames = [];
if (p.kind === 'png-still') frames.push(path.join(base, p.pattern || 'still.png'));
else for (let i = 0; i < p.frames; i++) frames.push(path.join(base, p.pattern.replace(/%0(\d+)d/, (_, z) => String(i).padStart(+z, '0'))));

const hash = crypto.createHash('sha256');
let decoded0 = null;
for (let i = 0; i < frames.length; i++) {
  const f = frames[i];
  if (!fs.existsSync(f)) { fail(`frame missing: ${f}`); continue; }
  const buf = fs.readFileSync(f);
  hash.update(buf);
  let d;
  try { d = decodePNG(buf); } catch (e) { fail(`frame ${i}: ${e.message}`); continue; }
  if (d.w !== p.size[0] || d.h !== p.size[1]) fail(`frame ${i}: size ${d.w}x${d.h} != ${p.size[0]}x${p.size[1]}`);
  if (i === 0) decoded0 = d;
}
const outSha = hash.digest('hex');
if (p.output_sha256 && !p.output_sha256.startsWith('<')) {
  if (outSha === p.output_sha256) ok(`output_sha256 matches (${outSha.slice(0, 16)}…)`);
  else fail(`output_sha256 mismatch: declared ${p.output_sha256}, computed ${outSha}`);
} else fail('output_sha256 is a placeholder — run layer-pack.py');

// ---- safety border + alpha on first frame ----
if (decoded0) {
  const { w, h, bpp, pix } = decoded0, s = p.safe_px;
  let leaked = 0, opaqueBorder = 0;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
    const onBorder = x < s || y < s || x >= w - s || y >= h - s;
    const a = bpp === 4 ? pix[y * w * bpp + x * bpp + 3] : 255;
    if (onBorder && a !== 0) opaqueBorder++;
    if (a > 0 && a < 255) leaked++; // partial alpha present (normal) — counted for info
  }
  if (opaqueBorder > 0) fail(`safety border violated: ${opaqueBorder} non-transparent px inside ${s} px border (frame 0)`);
  else ok(`safety border ${s} px clean (frame 0)`);
  if (bpp === 3) fail('no alpha channel (RGB PNG) — packet must be transparent RGBA');
  else ok(`RGBA alpha present; ${leaked} partially-transparent px (edge blending)`);
  if (strict && p.alpha === 'straight' && leaked > 0) ok('strict: straight-alpha edge blending consistent with transparent background');
}

for (const m of oks) console.log('PASS ' + m);
for (const m of fails) console.log('FAIL ' + m);
console.log(fails.length ? `PACKET REJECTED (${fails.length} fail)` : 'PACKET OK');
process.exit(fails.length ? 1 : 0);
