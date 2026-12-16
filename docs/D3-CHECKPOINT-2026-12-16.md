# D3 Water Cycle — CHECKPOINT (user-requested pause) — 2026-12-16

D3 paused mid-battery at user request. This file is the resume point.

## Landed (in this commit)
- `production/kits/water-cycle-kit/` — full kit:
  - `src/scene.ts` **rev-7 + CAM_KEYS v2** (winning structure: bedrock fill → sub-horizontal
    sub-horizon ribbons bottom-up (aquifer −0.30/−0.12, rock −0.12/0.30, subsoil 0.30+) →
    engraving/stipple/fossils/seep → green skin 0.34 LAST; far ridge peeks along main profile).
  - `src/kernel/hydro-kernel.ts` + test **28/28** (14 pure fns, no Math.random).
  - `src/kernel/render-kernel.ts`, `src/Root.tsx`, `src/WaterCycleDemo.tsx`, `src/index.ts`.
  - `tools/depth-audit.mjs` (rev-B: z = physical depth intent; **97 strict / 0 FAIL**).
- Determinism on final code: full render ×2 sha256 `7a440b3ae40cbf7ad53c714ce71fca1fffa8ccec5a62f132bf8c2c1533acc21b` identical.
- Graded: `/home/user/d3-cinematic.mp4` (12,192,859 B, crf17, sat 1.07, unsharp 5:5:0.7).
- Verified stills: `d3-v7-f0.png` (establish, GOOD), `d3-v7-f280.png` (rain hero, GOOD),
  `d3-v8-f225.png` (**battery item 4 literal — whole cross-section readable**).

## Resume checklist (in order)
1. Re-render `productions/d3-segments/seg-150-300.mp4` (current file aborted mid-write = SUSPECT).
2. Render `seg-300-450.mp4`.
3. RSS ≤ 600 MB measure (sampler: poll `ps -eo rss,comm` for chrome+node tree every 2 s, take max).
4. `node tools/emit-sidecar.mjs <segmentsDir> 450 <voWav> <out> <manifest> water-cycle-kit` →
   `python3 production/engine/assemble.py` + tamper test (expect ASSEMBLE FAIL: HASH MISMATCH).
5. Contact sheet (6 frames incl. f225) + user review ("ultra detailed" bar) → close §M (M7–M9).

## Commands
- still: `node_modules/.bin/remotion still src/index.ts WaterCycleDemo /home/user/<n>.png --frame=N`
- full:  `node_modules/.bin/remotion render src/index.ts WaterCycleDemo <out>`
- test:  `node_modules/.bin/tsc src/kernel/hydro-kernel.ts --outDir /tmp/hydrobuild --module commonjs --target es2020 --strict && node src/kernel/hydro-kernel.test.mjs`
- audit: `node tools/depth-audit.mjs`
- one Remotion render per bash call; `/usr/bin/time` does not exist (use bash `time`).
