# STEP 2b — TYPE LAYERS spec (v1 · 2026-12-17 · draft for build)
Type/tags become first-class scored layers instead of per-demo hardcoded `tag()` calls.

## Contract
- **layer.json entry** (per type layer):
  ```json
  {"kind": "type", "id": "title-01", "depth": 1.25, "font": "LilitaOne-Regular.ttf",
   "size_px": 62, "text": "HOW A SOLAR PANEL WORKS", "box": [420, 96, 1080, 130],
   "fill": "#3A2818", "bg": [244, 236, 214, 232], "border_px": 3,
   "in": {"u": 0.12, "dur": 0.30, "ease": "smoothstep"},
   "out": {"u": 0.95, "dur": 0.15, "ease": "smoothstep"},
   "motion": {"group": "parallax", "depth": 1.25}}
  ```
- Fonts pinned by filename from `/home/user/.local/share/fonts/` (LilitaOne titles, Manrope body —
  the two registered families; anything new = demonstrated need + register row).
- **Rules from the brief (binding):** type is NEVER hatched/engraved (engraving = plates only);
  type layers ride the FULL-FRAME group parallax at their depth (never per-sprite box);
  alpha premultiplied in every packet; text renders via PIL `ImageFont.truetype` (pango route
  is Manim-only). Arrow glyphs auto-map: `->` renders as `→`.
- **Placement law:** tag canvas = exactly (box w, h); drawn into a full-frame f4 RGBA layer,
  then transformed by the same affine as its depth group (`camScale^(1+1.15(d-1))`,
  `camX*(0.6+0.9d)`), composited with `over()` AFTER cards of the same depth.
- **Fade law:** `a = clamp((progress - in.u) / in.dur)`; `progress` = speed-integral `u` normally,
  but BEAT-LINEAR progress on `stillness` beats (u≡0 there — learned in solar demo QC round 3).
- **layer-check.mjs extension:** validates font ∈ pinned set, box inside frame with ≥24 px margin
  at max camera scale for the layer depth, in/out inside the beat, no `hatch` keys on `type`.
- **Determinism:** pure function of (score, frame index) — same ×2 law; PIL text rasterization is
  deterministic on one host (pinned PIL version in layer.json tool block).

## Build steps
1. `type_layers.py`: `render_type_layer(spec) -> ndarray (H,W,4) premultiplied`; replaces
   `solar_demo.tag/place()` (keep `tag()` as the low-level rasteriser).
2. score schema: `layers[]` array alongside `beats[]`; score-compile passes layers through
   verbatim (like `shot`/`x_from` — QC round 1 lesson: verify field pass-through with a diff).
3. Swap solar demo + motion demo tags to the new path (re-pin hashes — expected to change once).
4. VALIDATION §AB entry (field-audit + det ×2 + QC of fades incl. a stillness-beat endcard).

## Acceptance
- solar demo rebuilt from score-only tags (no hardcoded placements in the compositor) QC 4/4.
- layer-check rejects: hatched type, unpinned font, out-of-frame box at max scale, in/out outside beat.
- det ×2 byte-identical frames.
