# ANIMATION LAB STATE — Curiosity Animation Lab
**The permanent R&D department.** Updates after every experiment, benchmark, or release-gate change. Charter: `labs/animation-lab/README.md` · demos: `labs/animation-lab/DEMOS.md`.
**Last update: 2026-12-16 (late — full doc audit `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`; earlier snapshot `docs/reports/ANIMATION-CAPABILITY-STATUS.md` is a dated record).**

## Capability release board
| Capability | Stage | Evidence | Next gate |
|---|---|---|---|
| Motion Kernel — project/camera target fn (P1) | **Production Approved** | kernel 9/9; D1 accepted | — |
| Motion Kernel — page/cover geometry + bend (P2) | **Production Approved** | D1 end-state MAD 4.2 | — |
| Motion Kernel — hinge (P3) | **Production Approved** | D1 battery #2 | — |
| Motion Kernel — strip-mesh curl (P4) | **Production Approved** | D1 page turns (genuine deformation) | — |
| Motion Kernel — shadows/shade one-pass (P5) | **Production Approved** | D1 battery #5 | — |
| Motion Kernel — gear/crank/link/dial fns (ADR-0021) | **Production Approved** | mech-kernel 36/36; D2 accepted | — |
| Motion Kernel — hydro fns (evap/rain/flow/seep, T(t) purity) | **Validated (tests)** | hydro-kernel 28/28; D3 render deterministic | D3 user acceptance |
| Verlet paper/cloth | [Proposed] | — | demonstrated need (none yet) |
| Particles | **Validated (in D3 build)** | evap/rain/ember systems, seeded | D3 acceptance |
| Selective fluid/phenomena approximations | **Validated (in D3 build)** | sea swell, flowDash, seep | D3 acceptance |
| Asset Foundry v1 (part-gen, key, pivot registry) | **Validated (legacy pipeline)** | sprite-bake 38/38 deterministic | formal release |
| Distribution validator + budget governor | [Proposed] | — | Stage 7 |
| Deterministic frame-shard rendering tests | [Verified pattern] | D1/D2/D3/D4/D5 double-render sha-identical | **MK-9 harness DELIVERED** (`production/engine/det-harness.py`, proven `92e43d7b…`) |
| ManimCE scientific-graphics lane | **Benchmarked** | Cairo bench `d1349a6a`/`388e57b7` ×2, 2.2 s/124 MB | A4 manim-science-kit (assigned; lane blocked-on-limits) |
| PixiJS textured-mesh lane | [Proposed] | source-inspected only | A1 numeric bench (**Arena picks up 2026-12-16** — lanes blocked) |

## Engine assessment board
| Engine | Status | Notes |
|---|---|---|
| Remotion 4.0.537 | [Verified] PRODUCTION-VALIDATED | D1/D2/D3 kits |
| Remotion 4.0.231 (legacy) | [Verified] | airplane kit; divergence preserved (ADR-0017) |
| reelforge 7.4.0 | [Verified] PRODUCTION-VALIDATED | assembler + QC gate |
| FFmpeg n9.0.2 (imageio) | [Verified] | no ffprobe/-vsync on box |
| Python frame-bake (PIL/numpy) | [Verified] PRODUCTION-VALIDATED | D3/D4/ASoIaF pipelines, seam MAD 0.0 loops |
| ManimCE 0.22.1 (Cairo CPU) | [Tested] | deterministic bench; integration = A4 |
| PixiJS | [Untested] | bench = A1 |
| anidoodle engine v0.10.2 | [Untested] | code present; provisioning authorized post-audit |
| cinematic Skia board | [Unavailable] | skia-python not installed |
| Three.js (SwiftShader) | [Untested] | selective-3D only; out of current scope (ADR-0018) |

## Demo slate
| Demo | Theme | Status |
|---|---|---|
| D1 | Antique book | ✅ **USER-ACCEPTED** (3 visual passes; battery v3 8/8) |
| D2 | Mechanical system | ✅ **USER-ACCEPTED** ("mechanism is perfect"; rev-2 "pass"; battery 8/8) |
| D3 | Water cycle (ultra detailed) | ✅ **PASSED 2026-12-16 — accepted WITH quality/detail compromises (caveat mandatory); C1–C5 corrections executed same day (register §M2)** |
| D4 | Spatial environment (perspective/depth/occlusion/camera) | ✅ **BUILT + battery 6/6 — owner-ACCEPTED 2026-12-16 ("all gate of mine passed")** (register §N) |
| D5 | Scene→illustration transformation | ✅ **BUILT + battery 5/5 + chain — owner-ACCEPTED 2026-12-16 ("all gate of mine passed")** (register §P) |
Each demo package requires: source · assets · spec · dependencies · render commands · final video · performance measurements · visual evaluation · reusable components · known limitations. **No slideshow demos labeled as genuine animation.**

## Benchmarks & experiments
- Baseline: `BENCHMARK-ARCHIVE/2026-12-14-environment-baseline.md` + `docs/RENDER-BENCHMARK-BASELINE.md` (B1–B10).
- ManimCE Cairo bench (2026-12-15): 2.2 s / 124 MB / deterministic [Measured].
- ASoIaF frame-bake pack (2026-12-16): 150f PNG packer 63 MB ≤80 constraint; 4 seamless-loop MAD 0.0 proofs [Measured].
- Experiment logs: `EXPERIMENT-LOGS/` · failures: `FAILURE-ARCHIVE/`.

## Lab backlog (unordered)
~~MK-7..MK-9~~ **DELIVERED 2026-12-16 (§J2: gate profiles + run-gates + gen-spec stamps + det-harness)** · double-render diff harness formalization · contact-sheet + motion-glitch QC adoption · geometry-audit adoption · foley synthesis module · spec v3 schema · PixiJS verdict integration (A1) · ManimCE component kit (A4) · component library extraction (A5).
- **2026-12-16 — Lab permanent system established (framework):** charter `docs/ANIMATION-LAB-CHARTER.md` (discovery cycle §3, Asset Foundry §4) · registers: `docs/EXTERNAL-RESOURCE-REGISTER.md` (status vocabulary addendum), `docs/SKILL-UTILISATION-REGISTER.md`, `docs/ASSET-FOUNDRY-REGISTER.md`. Release discipline `docs/RELEASE-MANAGEMENT.md` (branch model activates at v1.0.0; current baseline pre-1.0.0 on main). Discovery success measure = new useful production capabilities, not repo count.

## STATE SYNC 2026-12-20 (docs sweep close; append-only)
Demo slate delta since 2026-12-16: studio-look demo chain accepted (D4 slice §X · CGD-1 §Y · look_pass_ffmpeg §Z · solar explainer §AA · Step 2b type layers §AE/§AF) · solar v2.1 delivered (28-part AF-008..037 library assembled) · **production demo battery (go queue): πr² ✓ (§AG) · WW1 ✓ (§AH) · MRI in progress · bombs/birds/spray/LPG queued** · Q5b review materials streamed to claude-b (awaiting reassembly + D4-slice motion review). Sweep digest: `docs/DOCS-SWEEP-2026-12-20.md`.
