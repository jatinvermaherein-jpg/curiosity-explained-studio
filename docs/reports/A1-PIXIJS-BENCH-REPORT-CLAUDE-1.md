# A1 — PixiJS Experiment B: numeric benchmark (Claude 1) · 2026-12-16

**Verdict: DEFER PixiJS on the CPU lane. Do not integrate now.**
Fix the D1 canvas renderer instead (it has a perspective-mapping defect Pixi would only mask) — see §4.
Evidence labels: [Measured] = I ran it, numbers below · [Verified] = checked against a primary file · [Reasoned] = inference · [Unverified] = not tested.

## 0. Scope and honesty limits
- Isolated: `experiments/pixi-bench/` only. Nothing in `production/**` was written; the D1 kernel is *imported read-only* (sha256 of `scene.ts` and `motion-kernel.ts` in `out/source-hashes.txt`).
- Repo snapshot = zip of `main` (files dated 2026-12-16 03:37). It does **not** contain `det-harness.py`/`run-gates.py` (MK-7/8/9) or §L2/§M2 of the register, so determinism was measured with my own harness (below); please re-run the claim with `det-harness.py`.
- **Machine:** this sandbox reports 1 CPU, 3.9 GB, Chrome for Testing 158 headless-shell, Node 22.23.5, software WebGL (SwiftShader via ANGLE). **No GPU.** [Measured: `out/results-*.json → env`]
- **Calibration vs arena's baseline:** I rendered the real D1 kit here (Remotion 4.0.537, concurrency 1, frames 225–314, includes the page turn): **4.78 fps marginal** (90 frames 40.5 s, ≈22 s fixed bundle+start). Arena's baseline is ≈1.7 fps (225 f in 127–138 s). So this sandbox is ≈2.8× faster than arena's lane: **compare ratios, not absolute fps.** [Measured]
- The task is a *subset* of D1 (3 flat sheets + 1 turning sheet + plate overlay + shadow polygon; no table, cover, vignette, Remotion). Canvas path here runs 5.95 fps vs 4.78 for the full D1 frame range → the subset is a fair proxy (within ~25 %), not the full scene.

## 1. Task (identical for every renderer)
1080×1920, 90 frames, fixed camera (D1 CAM_KEYS f=150 view), one sheet turning 0→1 with D1's bend/lift laws, same kernel geometry (`pageGrid`, `pointAtU`, `shadowOf`, `quadNormal`, `lambert`), same painter order, same flat per-quad lambert shading formula (D1's `rgba(30,18,10,a)` overlay, reproduced as a vertex-attribute mix in the Pixi shader), same textures (`paper-aged.jpg`, `plate-illustration.jpg`).
- `canvas` = the **verbatim D1 canvas-2D code** (`texTri/clipNear/viewTri/texQuadW/drawSheet`, extracted by script, only knobs added: `sub`, `rows`).
- `pixi` = PixiJS 8.23.0 `Mesh` with custom shader, one interleaved vertex buffer per draw, fixed-capacity buffers, `Graphics` polygon for the shadow, MSAA on. `pixi-noaa` = same with antialias off.
- `pixi-persp` = same, but sends view depth as `w` so the GPU interpolates UVs perspective-correctly. `*-rows` = textures every grid row (see §4).
- `ref` = canvas-rows at 4× subdivision in both directions (88×24 quads) = fidelity reference.

## 2. Results [Measured] (3 timing runs each, 90 frames, 6 warm-up frames discarded, fresh browser per run)
| renderer | fps (mean) | frame ms med / p95 | peak RSS-sum MB | peak PSS MB | double-render sha (same process / across 2 launches) |
|---|---|---|---|---|---|
| canvas (D1 as shipped) | **5.95** (6.08/5.85/5.92) | 171 / 211 | 557 | 253 | identical / identical |
| canvas-rows | 5.59 | 183 / 225 | 593 | 291 | identical / identical |
| pixi (MSAA) | **3.53** (−41 %) | 226 / 499 | 694 (+25 %) | 377 (+49 %) | identical / identical |
| pixi-noaa | 5.84 (−2 %) | 127 / 329 | 628 | 315 | identical / identical |
| pixi-persp (MSAA) | 3.50 | 232 / 487 | 693 | 376 | identical / identical |
| pixi-persp-rows (MSAA) | 3.46 | 241 / 491 | 697 | 386 | identical / identical |
Pixi time is almost entirely the GL render+flush (283 ms mean) — CPU prep/upload is ≈1 ms. MSAA costs ≈40 % of Pixi's time under SwiftShader. RSS-sum counts shared pages repeatedly; PSS is the fair number. Determinism = SHA-256 of raw RGBA of all 90 frames, rendered twice in one page and again in a second fresh Chrome launch (same host only).

## 3. Visual difference between the two renderers [Measured]
Canvas vs Pixi(MSAA), 10 sampled frames: **MAD 0.38/255, PSNR 45.5 dB, 0.18 % of pixels differ by >16, 0 % by >48.** Visually identical (side-by-side `out/side40.png`). Both use the same affine triangle mapping, so Pixi as written is **no more faithful** than canvas.

## 4. Perspective-control fidelity — the real finding [Measured]
Calibration texture (R=u, G=v) on the flat start frame vs exact camera-ray/plane geometry, error in texels of a 1024 texture (`uv-accuracy.py`):
| renderer | paper mean / p95 | plate mean / p95 / max |
|---|---|---|
| canvas (D1 as shipped) | **70.6 / 116.5** | **61.2 / 89.0 / 94.6** |
| pixi (affine) | 70.6 / 116.5 | 61.3 / 89.0 / 92.2 |
| canvas-rows | 2.6 / 4.7 | 3.4 / 5.7 / 14.1 |
| pixi-persp | 1.8 / 3.1 | 1.9 / 3.5 / 6.0 |
| pixi-persp-rows | 1.8 / 3.1 | 2.2 / 3.9 / 6.1 |
| ref (fine mesh) | 2.0 / 4.3 | 2.3 / 4.2 / 13.6 |
**Cause [Verified in code]:** D1's `drawSheet` builds a 22×6 grid but textures it with `quad = [world[i][0], world[i+1][0], world[i+1][nv], world[i][nv]]` — one **full-height** quad per strip (22 strips), so the 6 rows are used only for the shadow outline and normals. An affine map across a 1.15-unit-tall quad under perspective is off by ≈6–7 % of the texture at the hero camera; refining the mesh in u (my first reference) does not help. The sheet's v-direction bend is also never textured. D1 acceptance used the top-down end state, where affine is exact, so this is invisible to the battery but present mid-sequence.
**Fix cost [Measured]:** drawing all rows in canvas (`canvas-rows`) = **−6 % fps**, UV error 70→2.6 texels, error vs fine reference 6.2→3.6 MAD. Perspective-correct interpolation in WebGL is the more exact (1.8 texels) *and* needs no extra rows for planar parts — Pixi's real advantage, but it costs −41 % here.

## 5. Integration complexity [Reasoned; not run inside Remotion — [Unverified]]
- Needs WebGL in Remotion's Chromium: on CPU lanes that is SwiftShader (my harness used `--use-angle=swiftshader --enable-unsafe-swiftshader`); Remotion's own GL flag handling untested. Pixi init + texture upload are async → `delayRender/continueRender`; context loss handling needed.
- Determinism is proven only same-host/same-SwiftShader. A GPU lane (Colab T4) renders different pixels, so **frames would not be sha-identical across lanes**; ADR-0013 style claims would need a per-lane baseline. Canvas-2D has the same cross-machine caveat but one fewer moving part.
- Footprint: pixi.js 8.23.0 + 11 small transitive packages, 892 KB min bundle; extra ≈ +125 MB PSS per page.
- Licence [Verified from `node_modules/pixi.js/LICENSE` and package.json]: **MIT** (pixi.js 8.23.0, published 2026-11-11, >14 days old). Transitive: MIT/ISC/BSD-3. Dev tools: esbuild 0.28.2 MIT, playwright-core 1.65.2 Apache-2.0.

## 6. Decision
| option | verdict |
|---|---|
| Adopt Pixi (CPU lane) | **No.** −41 % speed, +49 % PSS, new GL/determinism/cross-lane risk, for no gain in the shipped (affine) form. No-AA parity (−2 %) loses edge quality. |
| Pixi + perspective-correct | **Defer.** Best fidelity, same cost as MSAA Pixi; only worth it if a GPU lane makes it cheap. |
| **Do now (D1 kit, Arena's file):** draw all rows (`canvas-rows`) | **Recommend.** −6 % fps for 25× lower mapping error and real v-bend. Re-run the D1 battery after. |
| Revisit Pixi | When a GPU render lane is approved and you want it for D4/D5 heavy scenes. One-off probe: run this bench on the Colab T4 (`npm i && node run-bench.mjs`; the harness flags in `FLAGS` need switching from SwiftShader to the GPU ANGLE backend). **GPU numbers are [Unmeasured]** — SwiftShader is the worst case for WebGL. |

## 7. Reproduce
`cd experiments/pixi-bench && npm install && node run-bench.mjs --runs 3 --only canvas` (one renderer per call; each ≈100 s) · `node run-bench.mjs --noshade --only …` and `--grad` for fidelity dumps · `python3 compare.py` · `python3 uv-accuracy.py`. Raw: `out/results-*.json`, `out/summary.json`, `out/uv-accuracy.json`.
Note: `out/results-ref.json` timing/hash predate the final definition of `ref` (canvas-rows ×4); only its dumped frames are used for fidelity. Known limits: one machine; my Pixi port, not an expert-tuned one; per-quad shading in Pixi is vertex-duplicated; texture mipmaps off in both; shadows are polygons in both.
