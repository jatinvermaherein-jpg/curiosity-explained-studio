# ENGINE REGISTRY — rendering/animation engines & their release status
Release gates: Experimental → Benchmarked → Validated → Production Approved (governance §5). Only **Production Approved** engines may be used for delivered videos.

| Engine | Version | Role | Environment tier | Release status |
|---|---|---|---|---|
| **Remotion** | 4.0.231 | PRIMARY scene host (2D/2.5D; frame-pure → shardable) | Production | **Legacy-in-service (Reels 01–08); NOT gate-certified** — governance §5 approval ADR pending (lane-1 C12) |
| **reelforge** | 7.4 | Production assembler (spec + VO-as-clock) | Production | **Legacy-in-service (Reels 01–08); NOT gate-certified** — governance §5 approval ADR pending (lane-1 C12) |
| **FFmpeg (imageio)** | v9.0.2 | mux/encode/grade/compositing | Production | **Production Approved** |
| **Python bake (PIL/numpy/cv2)** | — | sprite/sub-anim baking; future frame-bake scene engine | Production (bakes) / Lab (frame-bake engine) | bakes **Production Approved**; frame-bake engine = [Untested] |
| **faster-whisper** | 1.2.1 | VO word timings | Production | **Production Approved** |
| Motion Kernel (TS on Remotion) | P1–P6 + ADR-0021 + hydro | rigs/physics/deform/camera + mechanical + phenomenon fns | Production | **PRODUCTION-VALIDATED** (D1–D5 demos + batteries; kernel tests 9/9 + 36/36 + 28/28) |
| anatomy mechanism kit | audited 2026-12-14 | mechanism figures (D2) | Animation Lab | Experimental (not yet run) |
| anidoodle engine | 0.10.2 | painterly/mechanism sequences | Animation Lab | Experimental (not provisioned) |
| cinematic Skia board | — | documentary boards (D4/D5) | Animation Lab | Experimental (dependency missing) |
| ManimCE (Cairo CPU) | 0.22.1 | scientific-graphics lane | Animation Lab | Benchmarked (deterministic `d1349a6a`/`388e57b7` ×2); production proof = A4 |
| PixiJS (WebGL/SwiftShader) | 8.23.0 | mesh-deformation candidate (Experiment B) | — | **[Benchmarked — DEFERRED 2026-12-16]** A1: 2.3× slower than canvas-2D, byte-deterministic on-host; ADR-0026 |
| Three.js (SwiftShader) | — | selective 3D segments (≤10%) | Selective 3D | [Untested] |
| huashu parametric clips | 1.3.2 | explainer grammars (docs adopted) | reference | docs [Verified]; engine not adopted |
| lemo pipeline patterns | — | frame pipeline/audio reference | reference | reference only |

## Determinism requirements (ADR-0013)
Every engine used in production must satisfy: same spec + same assets → identical frames across runs and across frame-shard splits. Verified by double-render diff at the Validated gate. Seeded randomness only; physics state deterministic per shard.
