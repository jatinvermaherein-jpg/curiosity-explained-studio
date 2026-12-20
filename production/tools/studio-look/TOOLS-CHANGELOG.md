
## 2026-12-19 — STEP 2B: type-layer scoring (score-only demos) + sanctioned re-pin
- NEW type_layers.py: pinned-font type rasteriser (tag() moved verbatim from solar_demo), '->'→U+2192 arrows() auto-map,
  fade law (in × out, linear/smoothstep, clamp), validate_type_spec (font pin + never-hatched), render_type_layer
  (TRUE premultiplied full-frame), composite_type (1.25-depth group affine per demo convention).
- score-compile.py: `layers[]` verbatim passthrough + field-audit diff (exit 2 on mismatch).
- layer-check.mjs: SCORE mode for kind:"type" layers — font pin, hatch ban, ≥24 px margin at max scale for layer depth
  (per-beat camera max), in/out inside beat. 4 negative tests registered in §AE2.
- solar_demo.py: hardcoded tag placements REMOVED; layers[] composited per beat (score-only). `tag` re-export kept
  (solar_episode.py imports unaffected). progress = speed-integral u; beat-linear on stillness beats.
- motion_demo.py: tags from score.motion-demo.json layers[] (new score file); M1 gains out-fade before the zoom pass.
- RE-PIN ONCE (sanctioned: premultiplied borders + → glyph + M1 out-fade):
  solar demo: frames 3f72e19e… → 05b0b92f8f412cf027132be424b365b81dfa0343fa68ef6cbd1e99d7422e5f6d
              final  9135ec42… → be453a31ef5d498c4138146f37a7f2ea1bc6839c8faf17e5f8a636cfd1831a62
  motion:     frames 912cadb4… → 04df5a9ebfd5bc95a5dc7a3d89c6a880f0b457cc8009ab83ca769c282c568651
              final  ba5258ba… → 05b217b382403668c09ccc91d57eb7963a99754d8c873ac37a7712eb67fbb9cb

## 2026-12-19 — BATTERY 1: pi_demo.py (πr² wedge proof) + pins
- NEW pi_demo.py + score.pi-demo.json (22 s/660 f). Procedural engraved wedge plates (hatch law, plates only),
  apex-anchored rotation, premultiplied shadow fix, scored type layers (Manrope for math glyphs — LilitaOne π is broken).
- PINS: frames c481d8f010f837ac64beeace783d8fa49a62438eec66488ad7a59f50fdcd3d02 x2 · final
  3ad7a30bffd181559d4c42da62c4024837bac1565c1a41d39593ce80856070f3 x2 (17,931,578 B GRADED).
- 2026-12-20 (DEMO #2) **ww1_demo.py** + **score.ww1-demo.json** added (battery 2/6: WW1 alliance-domino): 6 labelled slabs topple −62° about the bottom-right tipping edge (`_pad_pivot`), spark at chain start, aftermath dimension line, seal endcard. Shots `circle-reveal|domino|aftermath|endcard`, seed 1914. DET ×2 pins `164ad7ed7f6a02e70b852ba12d3d7acea04b5735831cd86b656215a137cba80b` (VALIDATION §AH). Chain discipline: frame dirs deleted after manifest (ENOSPC incident §AH).

## 2026-12-20 — battery chain v1 + MRI demo + bombs demo
- NEW `battery_chain.py` — one-command demo pipeline: render ×2 → 660-line PNG manifests → PNGS-660 gate → frame self-clean → det compare → look_pass_ffmpeg → eq grade (sat 1.07 + unsharp, crf 17, bt709) → PIL QC strip (ffprobe-free). Disk gate ≥3 GB free first.
- NEW `mri_demo.py` + `score.mri-demo.json` — MRI mechanism (battery 3/6). First demo on the memory-safe region-compositing engine (see §AL memory engineering).
- NEW `bombs_demo.py` + `score.bombs-demo.json` — detonation mechanism ONLY (battery 4/6), reuses mri_demo region toolkit. Written; chain pending.
- FIXED per §AL: type boxes widened (text clipping), slice reveal-mask direction, arrow size 124 px, noise/vig float32, /tmp ban on frame PNGs.
- bombs_demo.py chain COMPLETE (det ×2 PASS, GRADED, §AM). birds_demo.py + score.birds-demo.json WRITTEN (battery 5/6, chain pending).
- birds_demo.py chain COMPLETE (det ×2 PASS, GRADED, §AN). spray_demo.py + lpg_demo.py + scores WRITTEN (batteries 6-7, chains pending).
- spray_demo.py chain COMPLETE (det ×2 PASS, GRADED, §AO).
- lpg_demo.py chain COMPLETE (det ×2 PASS, GRADED, §AP). DEMO BATTERY 7/7 COMPLETE.
- step0b_stills.py battery PASS (§AS — 16 stills, paper-edge 0px, FG-moves-more 3/3). unified_demo.py chain labels fixed (330/24). unified.py + demo spec committed (§AR).
