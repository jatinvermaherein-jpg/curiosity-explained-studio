# A5 — Reusable 2.5D Visual-Component Library

**Date:** 2026-12-16 · **By:** Arena (Claude 2 lane blocked on usage limits — coverage per LANE STATUS NOTE) · **Status:** SPIKE COMPLETE — owner/Arena review required before any adoption (per TEAM-ASSIGNMENTS A5 handoff law)
**Scope law:** component contract + spike only — **no new engine**, accepted kits untouched. File ownership respected: this report + `production/kits/component-spikes/**` ONLY.

---

## 1. Component inventory — provenance (which accepted demo proved each system)

| # | Component | Proving demo | Evidence (file:line) | Extraction |
|---|---|---|---|---|
| 1 | `CastShadow` (cast-shadow pass) | **D1 Antique Book** (accepted) | `antique-book-kit/src/scene.ts:4,8,131-135` — painter's-algorithm shadow pass, `shadowOf`, one geometry for shading + shadows | layered offset alpha silhouettes (3 layers, hard shadow — faithful to D1; no invented blur) |
| 2 | `MaterialGradient` (material gradients) | **D1 lambert shading + D4 Valley Traverse** (accepted) | `valley-kit/src/scene.ts:157` (sky linear gradient), `:199` (radial halo); `antique-book-kit/src/scene.ts:8` (`lambert`, `quadNormal`) | SVG linear-gradient material fill + soft light band (lambert stand-in) |
| 3 | `DofEdge` (DOF edge) | **D4 Valley Traverse** (accepted) | `valley-kit/src/scene.ts:72` — `PAR = {sky:0.15, mtn:0.30, hills:0.55, river:0.75, fg:1.15}` 5-layer parallax depth stack + horizon color-blend | depth-haze wash toward horizon color (far = more wash) — atmospheric DOF within the 2D/2.5D law (no 3D) |
| 4 | `DeterministicGrain` (deterministic grain) | **D4 Valley Traverse** (accepted) | `valley-kit/src/scene.ts:51-59` (closed-form LCG), `:509-515` (per-frame seeded 260× 2 px grain) | **EXACT LCG port** (bit-identical constants: 374761393 / 668265263 / 1274126177), per-frame seed `1000+frame` |
| 5 | `SplitToneGrade` (split-tone grade) | **D2 Mechanical + D3 Water Cycle battery chain** (accepted; D3 keeps its quality/detail-compromise caveat) | battery protocol grade `eq=saturation=1.07,unsharp=5:5:0.7 -crf 17 bt709` (recorded in VALIDATION-REGISTER D2/D3 rows + `docs/D3-CHECKPOINT-2026-12-16.md`) | `saturate(1.07) contrast(1.03)` + cool-screen / warm-multiply tint passes (unsharp mapped to contrast stand-in — noted) |
| 6 | `PaperTexture` (plate/paper texture motifs) | **D5 Journal (Scene↔Illustration)** (accepted) | `journal-kit/src/scene.ts:110` (paper sky), plate/hatch motif vocabulary | paper ground + double-rule plate border + rust tick row |

## 2. Spike render — all six composed (acceptance ≥3)

**`production/kits/component-spikes/out/a5-spike.mp4`** — 180 f (6 s), 1080×1920@30, libx264 crf 17.
Composition (`src/Spike.tsx`): `PaperTexture` ground → three `DofEdge` depth bands (mesa silhouettes, D4 parallax drift 4/9/16 px/s) → plate card (`MaterialGradient` + `CastShadow`, shadow angle/dist breathe on pure sin) → `DeterministicGrain` overlay (reseeded per frame) → `SplitToneGrade` wrapper.

**Determinism (double render, sha256): `aa6edfd83669670f` ×2 — PASS** (both runs first attempt; SERIAL concurrency=1).

QC strips: `component-spikes/still/spike-strip.jpg` (f20/90/160) — all six systems visible; depth stack legible far→near; grain + grade present.

## 3. Component contract

Full prop contracts in `production/kits/component-spikes/CONTRACT.md`. Determinism law for every component: pure `f(frame)` — no `Math.random`/`Date`/network/external assets; identity palette only; system fonts.

## 4. Integration notes (both lanes)

- **Claude 1 (A3p1 `scene-gearcrank.ts`):** `CastShadow` + `MaterialGradient` are drop-ins for mechanism plates (gear cranks sit on plates in D2's vocabulary). Import from `production/kits/component-spikes/src/lib.tsx` only after Arena review — do not copy code before adoption.
- **Claude 2 (A5 continuation → ⑧ integration):** the spike = the adoption candidate set. Before ⑧, decide per-component adopt/adapt/reject; wire adopted components into the engine's `fusion/components/journal-kit.tsx` vocabulary (journal-kit owns layout chrome, this kit owns 2.5D material/depth treatments — no overlap).
- **Engine lane (Arena, ⑧→⑨):** components are plain React — the hybrid engine can mount them under `gsap-choreo` channels without change (all motion stays `f(t)`).

## 5. Honest limits

- `SplitToneGrade`'s unsharp is a `contrast(1.03)` stand-in — true unsharp stays in the ffmpeg chain (`unsharp=5:5:0.7`); the component is a preview-grade approximation.
- `DofEdge` is haze-based (no raster blur) — deliberate: keeps determinism trivially byte-stable and stays inside 2D/2.5D.
- Spike is a component proof, not an art-directed scene; any creative use of these components gates on owner direction (creative-direction law).
- Accepted D1–D5 kits untouched (git status clean outside `component-spikes/**` + this report).

---
_A5 by Arena · handoff: report + bus DONE (Arena reviews before any adoption) · D3 quality/detail-compromise caveat travels with item 5's provenance._
