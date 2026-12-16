# ANIMATION CAPABILITY STATUS — 2026-12-16

## D1 — Antique Book (2.5D) — PRODUCTION-VALIDATED
- **Final accepted implementation:** `production/kits/antique-book-kit/` scene rev-6; three visual rounds closed by user ("pass"): M1 battery 7/7 + MK-5b (§K), visual pass 2 = ghost shadows / double border / book body / cover pop-out (§K.1), visual pass 3 = page-block side-quad occlusion fix + pale-band regression guard (§K.2).
- **Motion Kernel primitives used:** P1 `project()` (one projection, vertices+shadows) · P2 `pageGrid()/pointAtU()` bend geometry · P3 hinge (geometry @ bend 0) · P4 strip-mesh curl (genuine page deformation) · P5 `shadowOf`/shade one-pass · camera = `cameraAt()` target fn (not a primitive, per ADR-0016).
- **Render output:** `d1-assembled.mp4` 53,903,026 B (450f@30, 1080×1920) via 2 segments → MK-5b.
- **Acceptance tests:** battery v3 **8/8** — frame-0 ink 335,005 · seam 8.32 · end-state MAD **4.2** · plate visible f226 · leaks 0 · border Δ1.5 · determinism · RSS ≤500 MB · closed-book edges clean.
- **Determinism:** double-render sha256-identical [Measured].
- **Unfinished creative work:** chapter-2 caption/VO layer (user-requested scope, not scheduled). Technical: none inside D1.

## D2 — Mechanical System (2.5D) — PRODUCTION-VALIDATED (directive item "continue D2" = DONE)
- **Started & completed** 2026-12-15. Scene: `production/kits/mechanism-kit/src/scene.ts` (v1 `279e1f6` → rev-2 cinematic `d4b5e69`). 15 coupled parts: gear train (N24/16/32/12, tooth-phase algebra `meshA()`), crank wheel + connecting rod + piston, flywheel+belt+pulley, lever + 2 rigid links, dial face + needle, governor, escapement indicator — **every animated quantity = pure function of one master θ(t)** (coupling invariant tested).
- **Kernel primitives:** ADR-0021 five (`gearAngle`, `gearTeeth`, `crankSliderPos`, `linkAngle`, `dialNeedle`) rendered through ADR-0016 P1/P2/P5. `mech-kernel.test.mjs` **36/36 (re-verified today)**.
- **Assigned to collaborators:** A3 split — Claude 1 `scene-gearcrank.ts`, Claude 2 `scene-diallever.ts` + motion review (released 2026-12-15; queued behind lane limits).
- **Render/visual results:** user kinematics verdict "mechanism is perfect no bug"; rev-2 "pass". Battery **8/8** (§L): depth-audit rev-C 114 strict / 34 declared ties / 0 FAIL + 4 pixel probes · f200 whole-mechanism ✓ · determinism `36b4d9be…` ×2 · RSS 498 MB · MK-5b chain + tamper loud-reject.
- **Remaining blockers:** none. (Cosmetic grain-cache optimization measured = no speed win; accepted as-is.)

## D3 — Water Cycle (2.5D, "ultra detailed") — PARTIALLY IMPLEMENTED (in execution)
18 registered parts all pure T(t)-fns; hydro-kernel 28/28; depth-audit rev-B 97/6/0; CAM_KEYS v2 (f225 whole-cross-section pull-back = battery item 4 LITERAL); determinism `7a440b3a…acc21b` ×2; `d3-cinematic.mp4` 12,192,859 B. Register §M: M1–M6 PASS · **M7 in execution today** (seg-0-150 OK; seg-150-300 re-render; then seg-300-450 + sidecar + assemble + tamper) · M8 RSS sampler · M9 contact sheet + owner review.

## ManimCE — TESTED (bench) → integration PLANNED (A4 issued today)
- **Version/licence:** ManimCE **0.22.1**, MIT. **Installation:** isolated `/home/user/.manim-tools` (system python untouched). **Renderer:** Cairo (CPU) — chosen lane; GL rejected for now.
- **Dependencies:** cairo stack isolated with the venv; no production imports.
- **First representative animation:** `experiments/manim-bench/` — **deterministic** (frame set `d1349a6a`, mp4 `388e57b7` identical ×2), 2.2 s wall / 124 MB peak [Measured].
- **Integration with Remotion/Reelforge:** not yet — target = silent-segment producer feeding the MK-5b chain (`REELFORGE-REMOTION-CONTRACT.md`); A4 acceptance requires this verdict.
- **CPU performance:** bench numbers above; compare `RENDER-BENCHMARK-BASELINE.md` at A4 time.
- **Remaining work:** A4 manim-science-kit (assigned, Claude 1).

## PixiJS (Experiment B) — PLANNED (assigned A1; not started)
- **Installed?** No — no `experiments/pixi-bench/` yet (audited today: `experiments/` = `manim-bench` only).
- **Textured-mesh benchmark?** Not yet written — A1 defines it (identical page-turn/mesh task vs D1 canvas-2D strip-mesh).
- **Comparison / CPU-RAM / determinism:** pending A1 deliverable. Prior source-inspection verdict stands as hypothesis only: WebGL determinism is device-dependent vs our pure-math output — the numeric bench must confirm or kill adoption.
- **Adoption justified?** Undecided — evidence-gated on A1 numbers (adopt/defer with measurements).

## Runtime-share question (50/50 → actual)
The initial 50% 2.5D / 50% 2D target was **superseded by ADR-0023 (approved 2026-12-15): 80% 2.5D / 20% 2D** by final video runtime — evidence `docs/reports/ADR-0018-RUNTIME-SHARE-EVALUATION.md` (D1+D2 both 2.5D, user-accepted; cinematic 2.5D = the user's visual standard). 50/50 remains achievable trivially (both lanes proven), but the studio direction is now 80/20 with a healthy 2D lane (title cards, diagram beats, flat segments) — ManimCE + reelforge/airplane-kit keep that lane alive.

---
> **DATED SNAPSHOT — superseded in parts (2026-12-16 late doc audit).** Later same-day events: D3/D4/D5 built + batteried (D3 PASSED w/ quality-compromise caveat; D2 F1–F3 + D3 C1–C5 corrections executed) · MK-7/8/9 delivered · **C5 GPU TESTED PASS on Tesla T4** (owner released the lane; the "C5 skipped/owner-gated" lines above are historical) · ADR-0023 amendment: operative runtime-share = **50/50**, 80/20 = future option only. Live state: `CURRENT_STATE.md` + `docs/VALIDATION-REGISTER.md` + `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.
