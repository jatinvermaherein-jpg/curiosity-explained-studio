# SKILL-FUSION — how skills + GSAP + ManimCE + Remotion compose in the hybrid engine

**Status: EXPERIMENTAL (engine layer, A4 deliverable).** Not a released skill.

## Layer map (ultra-advanced hybrid engine)

| Layer | Tool | Role | Determinism |
|---|---|---|---|
| scientific core | ManimCE 0.22.1 | cross-sections, curves, process diagrams | proven ×2 (sha of manim source mp4, `tools/render_scene.py`) |
| easing language | GSAP (kit-local vendor, in-project only) | eased choreography, stagger law, timeline sampling | pure `easedAt()` sampling |
| assembly & dress | Remotion 4.x | journal dressing, OffthreadVideo handoff, VO-day overlay | Remotion lane determinism (E-lab bench) |
| timing law | skills canon (playwright/cinematic timing + RC polish) | entry 0.5–1.2 s, stagger 0.04–0.12 s, never-fully-stops loops | spec'd in `gsap-choreo.mjs` CANON |

## Skills canons actually applied

- **Timing (`playwright/cinematic + js-timing`):** entry 0.5–1.2 s → CANON.entry 0.55 s; micro-staggers 0.04–0.12 s → CANON.stagger 0.07 s; nothing animates longer than 1.2 s except the coupled rotation (2.6 s master spin — a focal action).
- **Focal-action law (`remotion-quality`):** exactly one focal action per beat (spark sweep = the S1 focal).
- **Loops (`remotion-advanced-animations`):** flow pulses in S2 never fully stop between waves (never-fully-stops law).
- **Visual depth (`photoshop` 5-layer minimum → adapted to 3 layers):** background paper/grid → plate+diagram → labels/journal rules.
- **Voice/timing (`heygen`, V2/day-timing):** label ≤3 words; on-screen text stays readable ≥1 s (labels written at t≈0.6 s, persist).
- **QC chain (`digitalsamba` techniques):** still-strip QC every stage — 3 frames per segment min; **`qc.py --fix` remains FORBIDDEN** (human review only).
- **Molecular accuracy:** ≤26 non-hydrogen atoms law NOT in scope here (no molecules in these scenes).

## A4 segment handoff contract (REELFORGE-REMOTION-CONTRACT verdict)

- ManimCE renders are the SOURCE segments: 1080×1920, 30 fps, libx264 crf≤18, yuv420p, faststart, **-an** (silent).
- Remotion consumes them via `OffthreadVideo` (no re-encode of source frames) and adds journal dressing + VO-day audio sidecar (sidecar follows D2 chain protocol: `<seg>__vo-mix.wav`).
- GSAP lives ONLY in JS runtime (vendor/ + alias); it never touches the render codec path.
- Determinism: manim layer proven sha ×2 (single-threaded encode `threads=1` — x264 frame-threading is NOT bit-stable); Remotion layer proven by E-lab canvas lane (byte-identical ×2).

## Honest limits

- GSAP easing in the Remotion layer is sampled, not tweened on canvas — no GSAP timeline dependency at render time.
- Journal dressing is CSS-layer based (no GPU effects) → deterministic in Remotion's headless Chromium.
- The hybrid demo in `fusion/` is a wiring proof; art direction of the journal layers follows the accepted studio identity (no subjective changes — owner feedback gates any revision).
