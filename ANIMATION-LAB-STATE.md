# ANIMATION LAB STATE — Curiosity Animation Lab
**The permanent R&D department.** Updates after every experiment, benchmark, or release-gate change. Charter: `labs/animation-lab/README.md` · demos: `labs/animation-lab/DEMOS.md`.

## Capability release board
| Capability | Stage | Evidence | Next gate |
|---|---|---|---|
| Motion Kernel — hinge/pivot rig | [Proposed] | — | implement for D1 (Stage 5) |
| Motion Kernel — strip-mesh page curl | [Proposed] | — | D1 |
| Motion Kernel — projection camera | [Proposed] | — | D1 |
| Motion Kernel — corner-pin/homography morph | [Proposed] | — | D1 |
| Motion Kernel — gear train / crank-slider | [Proposed] | — | D2 |
| Motion Kernel — springs/motion curves | [Proposed] | — | D1/D2 |
| Motion Kernel — verlet paper/cloth | [Proposed] | — | D3 |
| Motion Kernel — particles | [Proposed] | — | D3 |
| Motion Kernel — selective fluid/phenomena approximations | [Proposed] | — | D3 |
| Asset Foundry v1 (part-gen, key, pivot registry) | [Proposed] | white-key pipeline exists [Verified legacy] | D1 asset batch |
| Distribution validator + budget governor | [Proposed] | — | Stage 7 |
| Deterministic frame-shard rendering tests | [Proposed] | Remotion frame-purity [Verified] | Stage 7 |

## Engine assessment board (source-audited 2026-12-14; see `registry/engines.md`)
| Engine | Status | Notes |
|---|---|---|
| Remotion 4.0.231 | [Verified] working (2,133-frame render measured) | upgrade path 4.0.537 [Untested] |
| reelforge 7.4 | [Verified] working | assembler |
| FFmpeg (imageio v9.0.2) | [Verified] working | aac-mux recipe = documented failure mode |
| Python frame-bake (PIL/numpy/cv2) | [Untested] as scene engine | legacy sub-anim bakes [Verified] |
| anatomy mechanism kit | [Untested] in our identity | MIT · code present · needs headless capture harness |
| anidoodle engine v0.10.2 | [Untested] | code present; **provisioning (npm i) authorized post-licence audit** |
| cinematic Skia board | [Unavailable] | skia-python not installed; install authorized post-audit |
| huashu parametric clips | [Untested] | grammar cookbook adopted (docs); renderer not adopted |
| Three.js (SwiftShader) | [Untested] | selective 3D only; CPU cost unknown [Estimated] |

## Demo slate (approved — kickoff §5)
| Demo | Theme | Status |
|---|---|---|
| D1 | Antique book: approach → cover opens on spine → pages bend/turn → camera follows → page flattens to full-screen illustration | [Proposed] Stage 5 |
| D2 | Mechanical system: coupled gears/levers/pistons operating | [Proposed] Stage 5 |
| D3 | Scientific phenomenon: continuous natural process (fluids/particles/cause-effect) | [Proposed] Stage 6 |
| D4 | Spatial environment: perspective + depth + occlusion + camera through world | [Proposed] Stage 6 |
| D5 | Scene→illustration transformation with further animation | [Proposed] Stage 6 |
Each demo package requires: source · assets · animation spec · dependencies · render commands · final video · performance measurements · visual evaluation · reusable components · known limitations. **No slideshow demos labeled as genuine animation.**

## Benchmarks & experiments
- Baseline environment record: `BENCHMARK-ARCHIVE/2026-12-14-environment-baseline.md` [Measured]
- Legacy render benchmark: 2,133 frames / 390 s = 5.44 fps, peak RAM ≈ 1.16 GB [Measured 2026-12-14]
- Experiment logs: `EXPERIMENT-LOGS/` (empty — first entry expected at D1 spike)

## Lab backlog (unordered)
Seeded randomness discipline for determinism (ADR-0013) · double-render diff harness · contact-sheet + motion-glitch QC adoption (stick-scene taxonomy) · geometry-audit adoption (anatomy discipline) · foley synthesis module unification · spec v3 schema draft · provisioning audits (anidoodle deps / skia-python).
