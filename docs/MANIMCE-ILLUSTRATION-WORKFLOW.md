# MANIMCE ILLUSTRATION WORKFLOW — cartoon & layered scenes (Part 1 of the extended-toolkit directive)

**Status:** workflow doc (2026-12-17). Demo A (cartoon scene) PENDING — claims below are from source-level verification of the installed ManimCE 0.22.1 + docs, marked where untested.
**Engine law:** ManimCE = MIT, pinned at `/home/user/.manim-tools` (v0.22.1). Never the banned manim-mcp servers (wstcpyt, paulnegz).

## A. SVG cartoon assets (`SVGMobject`)
- Import vector illustrations with `SVGMobject(path)`. **Never assume `svg[0]`, `svg[1]` map to meaningful parts** — `SVGMobject` flattens `<g>` structure into point-mobjects in document order; a hand-authored SVG can reorder/merge paths. Discipline:
  1. Author assets as **separate SVG files per animatable part** (head, arm, prop) OR keep one file but verify the child order empirically (print `len(svg)` + `submobjects` names once, then hard-code the verified mapping in the scene).
  2. Give every part a stable pivot: recentre with `move_to`/`shift` right after import; record the anchor in the scene constant table.
  3. Recolour via `set_fill(color, opacity=…)` / `set_stroke`; transforms via `animate.shift/rotate/scale` — all deterministic.
- Layer relationship is **z-order = list order**; `bring_to_front`/`to_back` when a prop must cross layers.

## B. PNG / raster artwork (`ImageMobject`)
- Use for watercolour/hand-drawn art, textures, documentary plates, generated illustrations.
- **Independent movement needs separate transparent PNGs** — a flattened image cannot move its parts. Asset-foundation law: export layers (background / body / accent) as separate RGBA PNGs with a 4 px transparent safety border (STUDIO-LOOK layer packet contract).
- Transitions that work well on raster: `FadeIn/Out`, `MoveAlongPath`, `Rotate`, `ScaleInPlace`, `Wiggle` (sparingly). `Transform` between two `ImageMobject`s is a pixel morph — prefer cross-fade for style safety.

## C. Cartoon motion — geometry, not rate functions
- Rate functions (`smooth`, `there_and_back`, `wiggle`) control **timing only**. True **squash-and-stretch must change geometry**: animate `stretch` factors (`mob.stretch(f, dim=1)` / `apply_matrix`) or scale non-uniformly via `animate.scale(fx, scale_y=fy)` — in a `Succession` so volume reads constant (squash 1.15×0.87 ↔ stretch 0.87×1.15).
- Anticipation/settling: `Succession` — overshoot target by 4–8 % then settle; follow-through on appendages = delayed `Rotate` with smaller amplitude and `rate_func=rush_from`.
- Keep every move purposeful (one current per scene — MOTION law); no perpetual jitter except declared loops (`story_loop` equivalents = `always_redraw` or explicit looping `AnimationGroup`).

## D. Determinism & render rules (unchanged studio law)
- `threads = 1` in `manim.cfg`; `Renderer.Cairo` line rendering; final `-crf 17`; PNG-sequence + stream-copy remux for byte-determinism (`tools/render_scene.py` pattern).
- Transparent-background diagram exports for STUDIO-LOOK layer packets: `--format=png` + `--disable_caching` where needed; alpha = straight; validate with `production/tools/studio-look/layer-check.mjs`.
- A successful CLI render is not visual acceptance — contact-sheet every scene.

## E. Voiceover & slides (complementary, per Part 1 D/E)
- manim-voiceover (MIT): evaluate with **owner WAV authoritative** (never TTS-replace final narration). Requires SoX native dep — verify before adoption.
- manim-slides (MIT): optional presentation tool; must never become a required dependency of ordinary rendering.

## F. Gotchas (measured)
- **`manim.cfg` is read from the CWD** — rendering from a directory without the cfg silently falls back to defaults (opaque black background instead of `background_opacity = 0`). Always render from the directory containing the kit `manim.cfg`, or pass `--config_file`. Symptom: "transparent" exports composite as opaque black cards (hit in CGD-1 shot B QC, 2026-12-17).
- `--format=png` writes only the FINAL frame. Full RGBA sequences: hook the frame-queue `put()` (see `experiments/d4-slice/d4-graph.py`), or the key-colour fallback per STUDIO-LOOK kill rule.
- The cairo frame buffer is **premultiplied** alpha — declare `alpha: premultiplied` in layer packets and composite with `src + dst·(1−a)`.
