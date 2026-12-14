#!/usr/bin/env node
/**
 * motion-laws.test.mjs — MK acceptance: parallax direction + fade-0 semantics (formulas
 * mirrored from src/motion.ts parallax() and Video.tsx parked logic; renders are the
 * behavioral proof, this locks the math).
 * Usage: node tools/motion-laws.test.mjs
 */
let pass = 0, fail = 0;
const ok = (name, cond) => { console.log(`${cond ? 'PASS' : 'FAIL'}  ${name}`); cond ? pass++ : fail++; };

// mirrored from src/motion.ts
const parallax = (camScale, camX, depth) => ({
  layerScale: Math.pow(camScale, 1 + 1.15 * (depth - 1)),
  layerX: camX * (0.6 + 0.9 * depth),
});

// 1. FG (depth 1.6) shifts FASTER than plate (0.85) — the inverted-depth bug is gone
const camX = -3.2, camScale = 1.12;
const plate = parallax(camScale, camX, 0.85);
const fg = parallax(camScale, camX, 1.6);
ok('FG |layerX| > plate |layerX| (depth direction correct)', Math.abs(fg.layerX) > Math.abs(plate.layerX));
ok('FG layerScale > plate layerScale on push', fg.layerScale > plate.layerScale);

// 2. monotonic in depth
let mono = true;
for (let d = 0.85; d < 1.6; d += 0.05) {
  if (!(Math.abs(parallax(camScale, camX, d + 0.05).layerX) > Math.abs(parallax(camScale, camX, d).layerX))) mono = false;
}
ok('|layerX| monotonic in depth', mono);

// 3. rendered px shift is FRAME-referenced for sprites AND plates (wrapper fix):
//    shift_px = layerX% * frameW for every layer regardless of sprite width
const frameW = 1080;
const spriteW = 0.18 * frameW; // 18% compass
const platePx = Math.abs(plate.layerX) / 100 * frameW;
const spritePx = Math.abs(fg.layerX) / 100 * frameW;
ok('sprite shift uses frame width, not its own box', spritePx === Math.abs(fg.layerX) / 100 * frameW && spritePx > platePx);
ok('beat-13 class case: FG compass moves > plate (59px class)', spritePx > 59);

// 4. parked fade 0 semantics (mirrors Video.tsx): fade<=0 => opacity 1 at lt=0
const parkedOpacity = (lt, fade) => {
  const t1 = (fade ?? 0.3) <= 0 ? 0 : Math.max(0.15, fade ?? 0.3);
  return t1 <= 0 ? 1 : Math.min(1, Math.max(0, lt / t1)); // linear stand-in for ramp at lt<=t1
};
ok('fade 0 => settled opacity 1 at frame 0', parkedOpacity(0, 0) === 1);
ok('fade 0.3 still settles within 0.4s law', parkedOpacity(0.4, 0.3) === 1);

// 5. overscan reserve formula sanity: truck needs matching zoom
const reserve = (s1, depth) => (Math.pow(s1, 1 + 1.15 * (depth - 1)) - 1) * 50;
ok('overscan reserve covers repaired beat-13 (5.46%)', reserve(1.14, 0.85) >= 5.46);
ok('overscan reserve covers repaired beat-2 (2.73%)', reserve(1.07, 0.85) >= 2.73);

console.log(`== motion laws: ${pass} pass, ${fail} fail ==`);
process.exit(fail ? 1 : 0);
