# A1 — PixiJS Experiment B: numeric bench REPORT

**Date 2026-12-16 · Owner-gate item ("PixiJS evaluated + adoption decision documented") · Bench executed by Arena (both collaborator lanes at usage limits; owner reallocated, Arena took it over).**

## 1. What was measured [All Measured]

Identical task, two renderers, one host: a **strip-mesh page-curl** (the D1 deformation class — 48 vertical strips rolling around a moving cylinder with lambert-ish shading, ink seams, contact shadow), driven by one shared pure-math module (`experiments/pixi-bench/src/curlMath.ts`), rendered as Remotion compositions at **1080×1920, 90 frames @30 fps**:

- **Lane C (reference):** canvas-2D fills + strokes (the D1-class path).
- **Lane P (candidate):** PixiJS **8.23.0** (MIT) `MeshSimple` vertex-mesh + tint, WebGL under headless Chrome **SwiftShader** (`--gl=swangle`).

Environment: Remotion 4.0.231 host (shared kit node_modules, read-only), Debian 13, 2 vCPU, 1.98 GB RAM, no GPU. Each lane rendered **twice, serially**.

## 2. Results [Measured]

| Metric | Lane C (canvas-2D) | Lane P (PixiJS/WebGL) | Verdict |
|---|---|---|---|
| Wall A / B (incl. bundle ≈3 s) | **21.81 s / 17.90 s** | 38.93 s / 38.34 s | **canvas ≈ 2.3× faster** |
| Derived frame rate (90f / (wall−3s)) | 5.8–6.2 fps | 2.5–2.6 fps | canvas wins on this host |
| Max RSS A / B | 563,756 / 571,096 KB | 570,804 / 572,324 KB | ~equal (≈558 MB vs 559 MB) |
| **Byte determinism** (mp4 sha256 ×2 runs) | `e71848743cf8…3389` **IDENTICAL** | `a4a268b53895…4946` **IDENTICAL** | **BOTH deterministic** |
| Frame-hash determinism (5 samples ×2 runs) | 5/5 IDENTICAL | 5/5 IDENTICAL | both ✓ |
| Cross-lane fidelity (same frame, MAD /255) | — | 0.005–1.65 (f089 end-state **0.005**) | same geometry, seam-rasterisation deltas only (px>16 ≤ 4.9%, peak 77/255 at edge pixels) |

Smoke sheet `experiments/pixi-bench/out/smoke-sheet.jpg` shows both lanes drawing the same curl (left = canvas, right = pixi).

## 3. Hypotheses — confirmed or killed

1. **"WebGL determinism is device-dependent vs our pure-math output"** → **PARTLY RESOLVED:** on the canonical CPU host (SwiftShader), PixiJS is **byte-deterministic across runs** (mp4 + frames identical). The residual risk is only *cross-device* GPU variance — which ADR-0013 already fences: deliverable frames render on the pinned CPU host only, so a GPU path can never silently change outputs.
2. **"PixiJS mesh rendering should earn a production lane for 2.5D deformation"** → **KILLED on this host:** 2.3× slower than canvas-2D at 48 strips with no fidelity or determinism advantage, and RSS equal. Under zero-spend + canonical-CPU law there is no compensating benefit.

## 4. Verdict (recorded as ADR-0026)

**DEFER PixiJS — canvas-2D + Motion Kernel stays the production deformation lane.** PixiJS is registered **[Benchmarked — Deferred]**. Re-evaluation triggers (any one):
- a GPU production host is ever authorised (then re-run this bench on it), or
- scenes need >~200 simultaneously-deforming strips where WebGL batching may flip the ratio, or
- a shader-only effect (displacement/mesh-warp/lighting) is required that canvas-2D cannot express.

## 5. Reproduce
```bash
cd experiments/pixi-bench
python3 runbench.py node_modules/.bin/remotion render src/index.tsx CanvasCurl out/canvas-runA.mp4
python3 runbench.py node_modules/.bin/remotion render src/index.tsx PixiCurl   out/pixi-runA.mp4 --gl=swangle
```
Artefacts kept: `out/{canvas,pixi}-run{A,B}.mp4`, `out/smoke-sheet.jpg`, `out/m-*.json` (wall/RSS). Extracted PNG frames were hashed then deleted (workspace diet); hashes = the determinism proof above and in `out/hashes.txt`.

## 6. Honest limits
- One task class (strip-mesh curl), one scale (48 strips). Not a general WebGL benchmark.
- Fidelity deltas measured, not eyeballed beyond the smoke sheet; seam AA differences are expected (canvas stroke vs GL fill).
- Cross-device GPU determinism NOT tested (no second GPU device available; fenced by ADR-0013 anyway).
- pixijs-skills pack remains DISCOVERED (SKILL-UTILISATION-REGISTER); this bench used raw pixi.js only.
