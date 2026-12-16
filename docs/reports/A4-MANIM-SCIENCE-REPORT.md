# A4 — ManimCE manim-science-kit + Ultra-Advanced Hybrid Engine

**Date:** 2026-12-16 · **Owner verdict:** pending owner sign-off · **Stage 7 deliverable (A4)**
**Status:** COMPLETE (built + verified + benchmarked; owner acceptance pending)
**Engine scope (owner 2026-12-16):** "combine skills and things like manim remotion and produce ultra advance engine" — GSAP + ManimCE + Remotion + skills fusion, "less errors, broader and detailed".

---

## 1. What was built

### 1.1 `production/kits/manim-science-kit/` (ManimCE 0.22.1, python 3.13)

| File | Role |
|---|---|
| `manim.cfg` | [CLI] 1080×1920 @ 30 fps, bg `#F5EAD4`; [video_encoder] libx264 yuv420p; [video_encoder.options] **crf=17 preset=medium threads=1** (MK-5b spec met natively) |
| `scenes/science_scenes.py` | 3 deterministic scene classes + studio-identity helpers (`badge`, `gear`, `leader`); palette INK/PAPER/RUST/SAGE; labels ≤3 words; no random |
| `tools/render_scene.py` | double-render + sha256 determinism gate + stream-copy remux (`-c:v copy -an -movflags +faststart`) → `segments/<seg>.mp4`; prints wall/RSS/meta |
| `fusion/` | **hybrid engine layer** (below) |
| `segments/ media/ still/` | outputs + QC strips (`still/*-strip.jpg`, `final-3scenes.jpg`) |

### 1.2 The three scenes (recipe types, kit spec)

| # | Class | Type | Story | Length |
|---|---|---|---|---|
| 1 | `AntikytheraGears` | labelled cross-section | 3-gear epicyclic train (N24·N16·N32), coupled rotation by tooth ratios, leader labels, tooth-phase lock | 7.93 s (238 f) |
| 2 | `ThreeHearts` | process/flow loop | octopus: 2 gill hearts + 1 body heart; vessel loops with never-stopping flow pulses; phased beats | 10.23 s (307 f) |
| 3 | `HalfLife` | graph-and-curve | N(t)=N0·½^(t/t½); deterministic 32→16→8→4 particle cloud; dashed t½ guides; STIX formula | 8.00 s (240 f) |

### 1.3 `fusion/` — the ultra-advanced hybrid engine

| File | Role |
|---|---|
| `fusion/gsap-choreo.mjs` | GSAP-eased choreography module: `CANON` timing law (entry 0.5–1.2 s, stagger 0.04–0.12 s, never-fully-stops), pure `easedAt()/staggerProgress()/framePlan()` samplers, S1 beat sheet |
| `fusion/remotion-journal-dressing.tsx` | Remotion layer: `OffthreadVideo` handoff of manim segments + 3-layer journal dressing (side rules + progress bar, bottom caption chip, deterministic grain), GSAP-eased beat plan |
| `fusion/remotion-demo/` | working Remotion project (shared node_modules symlink, webpack alias `gsap` → kit-local vendor, `threads=1`-style SERIAL concurrency=1) → rendered demo below |
| `fusion/vendor/gsap-pkg/` | GSAP 3.13.0, **kit-local, git-ignored (never redistributed)** — fetch recipe in `fusion/vendor/.gitignore` note + this report |
| `fusion/SKILL-FUSION.md` | layer map + which skill canons were applied + honest limits |

**Rendered hybrid demo:** `fusion/remotion-demo/out/hybrid-s1-dress.mp4` — 8.04 s, 1080×1920@30, h264 crf 17, manim S1 inside the journal dressing (QC stills `still/hybrid-*.png`). Remotion muxes a silent AAC track (its default); **chain segments themselves remain `-an`** per the segment contract.

**GSAP fetch recipe (not committed):** `curl -sL https://registry.npmjs.org/gsap/-/gsap-3.13.0.tgz -o gsap.tgz && tar xzf gsap.tgz && mv package gsap-pkg && rm gsap.tgz` (in `fusion/vendor/`).

---

## 2. Bench — wall/RSS vs `docs/RENDER-BENCHMARK-BASELINE.md`

Baseline lanes (A1, 90 f @ 1080×1920): canvas-2D 21.81 s / 563 MB (242 ms/f) · PixiJS 38.93 s / 570 MB (432 ms/f).

| Scene | frames | wall (cold → warm) | RSS | ms/f (warm) |
|---|---|---|---|---|
| AntikytheraGears | 238 | 12.5 s → 3.7 s | 640–660 MB | **16** |
| ThreeHearts | 307 | 14.9 s → 5.7 s | 544–551 MB | **19** |
| HalfLife | 240 | 14.0 s → 5.0 s | 466–487 MB | **21** |

**Verdict:** ManimCE is **~12–25× faster per frame than the A1 web lanes** on this host (vector mobjects vs per-frame raster of 48 strips), RAM comparable. It does NOT replace the Remotion lane for VO-day dressing/assembly — it replaces the *diagram authoring* lane. (Numbers appended to the baseline doc as the ManimCE lane.)

## 3. Determinism (double render, sha256 of manim source mp4)

| Segment | run1 → run2 | verdict |
|---|---|---|
| s1-gears | `c601f8770b8b79a7` ×2 | **PASS** |
| s2-hearts | `d0539318812f828a` ×2 | **PASS** |
| s3-halflife | `dce8aa16bb55011b` ×2 | **PASS** |

Remuxed segments (stream copy + faststart): `848872f85970ec6b` (s1, 1,378,210 B) · `c29686c4b85375b2` (s2, 936,380 B) · `46f363a75b550e9f` (s3, 303,555 B).

**Determinism lesson (recorded):** x264 **frame-threaded encode is NOT bit-stable** across runs (PSNR inf across all frames proved pixel-determinism; only the bitstream jittered). Fix: `threads = 1` in `[video_encoder.options]`. Pixel-determinism of the Manim stage itself is proven regardless.

## 4. Spec compliance (REELFORGE-REMOTION-CONTRACT verdict — A4 handoff clause)

- ✅ 1080×1920, 30 fps, libx264, crf 17 (≤18), yuv420p, `-an`, `+faststart`
- ✅ Deterministic (sha ×2) — the contract's segment-handoff requirement
- ✅ OffthreadVideo-consumable (Remotion demo proves the handoff)
- ✅ Labels ≤3 words (DRIVE / IDLER / RING GEAR / GILL L / GILL R / BODY / N(t) / t½ × n)
- ✅ Studio identity respected (journal palette, badges, caveat notes); no subjective creative changes

## 5. QC + honest limits

- Still-strip QC after every stage (`still/s1-strip.jpg`, `s23-strip.jpg`, `final-3scenes.jpg`, `hybrid-f*.png`). QC caught and fixed: star-shaped teeth (tooth angle math), label clipping (frame units + label placement), x264 nondeterminism, badge collision in dressing.
- **Limits:** (1) Manim text uses Pango system fonts (Lilita One/Manrope/STIX Two Math/Caveat via `~/.local/share/fonts`) — portable only with the font files; (2) scenes are single-shot, no camera moves (v1); (3) GSAP layer is sampled (pure f(t)), not a live timeline — by design for determinism; (4) hybrid journal art direction = wiring proof of the accepted identity, owner gates any visual revision; (5) Remotion demo carries a silent AAC track (not a chain segment).

## 6. Skill application register (what-borrowed)

| Skill | Canon borrowed | Where |
|---|---|---|
| playwright (timing) + js-timing | entry 0.5–1.2 s, stagger 0.04–0.12 s | `fusion/gsap-choreo.mjs` CANON |
| remotion-advanced-animations | never-fully-stops loops | S2 flow pulses |
| remotion-quality | one focal action per beat | S1 spark sweep |
| photoshop | 5-layer depth → 3-layer adapt | plate/grid → diagram → labels/journal |
| heygen (V2/day-timing) | ≤3-word labels, text ≥1 s on screen | all scenes |
| digitalsamba (techniques) | still-strip QC every stage | `still/*`; **`qc.py --fix` never used (FORBIDDEN)** |

---
_A4 by Arena · verified outputs above · owner acceptance pending · GSAP: proprietary/no-charge, in-project only, never redistributed._
