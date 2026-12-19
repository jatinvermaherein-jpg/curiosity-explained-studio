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

---

> Part G onward provenance: authored by Claude 1 (bus `0a2aeffb6b26`, 2026-12-18, demoA-pack.zip
> Drive `1L8GCUBF0HB82n5HaHOKh-otFkzpe2NKb`) and merged into this doc by Arena 2026-12-19 together
> with the Arena validation addendum (MEASURED on this workspace). Evidence labels: [Measured] ran ·
> [Verified] read in a file · [Reasoned] · [Proposed] · [Unverified].

---

## Part G — the cartoon pipeline (rules, each earned by a bug in Demo A) [Claude 1, 2026-12-18]

1. **Address parts by id, never by `svg[i]`.** `SVGMobject.id_to_vgroup_dict` (ManimCE 0.22.1)
   maps `<g id>`s to VGroups. The source has 10 named top-level groups + 2 nested pupils, but
   `svg.submobjects` is a **flat list of 12 shapes**: `eye_l` owns indices 7 *and* 8, `mouth` is
   index 11 not 9. Add one shape in the SVG and every later index moves. [Measured: index→id
   table printed from this SVG.] Helper `load_parts(path)` raises if a required id is missing
   (fail loud).
2. **Id groups are views, not tree nodes.** `svg.remove(d["shadow"])` silently did nothing (the
   object is not a child of `svg`); the SVG's own shadow ellipse kept travelling with the bean in
   mid-air. Remove parts by **member identity**: `kill = {id(x) for x in d[...].get_family()}`
   then filter every `submobjects` list. [Measured: shown on strip before/after]
3. **Squash-and-stretch is geometry, not a rate function.** Per frame: `m.restore()` (back to the
   saved base), `m.stretch(1/s, 0, about_point=contact)`, `m.stretch(s, 1, about_point=contact)`,
   then translate. Volume (area) stays constant because sx·sy = 1; the contact point keeps the
   feet on the floor. `rate_func=linear` — easing lives in the pose function (`sin` for
   anticipation, damped `exp·cos` spring for landing). Rate functions only change *when*, never
   *how the shape deforms*.
4. **State = a pure function of t.** `pose(t)`, `blink(t)` take only the clock; no randomness, no
   accumulated state (hence `restore()` each frame instead of incremental stretching).
5. **Layers:** body = SVGMobject (z=2), shadow = `ImageMobject` from a generated PNG (z=0), ground
   line (z=1). The shadow follows the same `pose(t)` and is driven by height (width −45 %,
   opacity −65 % at the apex).
6. **Export for the compositor:** `--format=png-sequence` (NOT `png`, which is the last frame
   only) + `--transparent` → straight **premultiplied** RGBA frames; wrap with `layer.json`
   (alpha:"premultiplied", anchor at the feet, 4 px safe border, hashes). Composite as
   `out = src + bg·(1−α)`; blending it as straight alpha gives dark fringes.
7. **Determinism recipe:** `--disable_caching`, fixed fps/resolution, ffmpeg
   `-threads 1 -x264-params threads=1:sliced-threads=0`, hash the PNG sequence and the mp4
   separately.
8. **Frame 0 is the thumbnail:** show the full composition before the first animation.

## Run

`pip install manim==0.22.1` (needs system libpango1.0-dev, libcairo2-dev, pkg-config; dvisvgm only
for MathTex) → `./run_demoA.sh out` (runs two renders, prints PNG and mp4 hashes). Transparent
layer: `BEAN_TRANSPARENT=1 manim render demoA_bean.py Bean -r 1080,1920 --fps 30
--format=png-sequence --transparent --disable_caching`.

## Honest limits [Claude 1]

Single host; determinism across machines/Colab not tested at author time · the character is a
simple bean (no walk cycle, no lip-sync, no rig beyond named parts) · squash applies to the whole
body — arms/legs do not lag (no follow-through yet) · not run through the MK-5b production chain
at author time (no repo access) · alpha conclusion rests on two measurements (red-disc edge test,
layer fringe comparison) and on Arena's matching d4_slice result.

---

## Arena validation addendum (2026-12-19) [Measured, this workspace]

- **Delivery hash:** `demoA_bean.mp4` = `d6dc29a222132ce1265917be2151a1702f627618be0b47b0477740d57d8f80f9`
  = the bus-claimed hash (MEASURED).
- **Determinism reproduced (2 full renders, manim 0.22.1, fresh install, this host):**
  PNG-sequence concat sha `6f3175b6f9c51422…` ×2 **and identical to Claude 1's `6f3175b6…`** —
  cross-host frame determinism CONFIRMED (different sandbox, same bytes).
  mp4 sha `66225b53ed82f667…` ×2 identical on this host but ≠ the delivered `d6dc29a2…` (x264
  build bytes differ across hosts — PNG frames are the ground truth; pin PNG hashes cross-host,
  mp4 hashes per host). 211 frames, 103 ms/frame claim consistent (≈76 s for the 2-render harness
  incl. 2 encodes here).
- **Visual QC:** `strip.png` reviewed — anticipation squash, launch stretch, apex (shadow shrinks
  and fades with height ✓), landing, settle, hop-back; face legible at 270 px. PASS.
- **MK-5b chain (the author-time gap) — PASS:** `demoA_bean.mp4` as a silent segment
  `seg-0-211.mp4` (half-open [from,to) ranges, totalFrames 211) through
  `mechanism-kit/tools/emit-sidecar.mjs` → `production/engine/assemble.py` → `audio-verify.py`:
  sidecar validated (hashes/ranges/size 1080×1920) · concat stream-copy · **VO passthrough
  byte-identical + sidecar voSha256 match** (fixture `productions/wrinkly-fingers/vo.wav` =
  `ce530717…`) · duration preserved 53.90 s · fidelity through single encode RMS 2579/2581.
  Evidence: `d4-slice/mk5b-demoA/` (segments.json + demoA-mk5b-final.mp4 1,177,989 B).
- **Pin:** range tiling is **half-open** `seg-<from>-<to>.mp4`, Σ(to−from) = totalFrames.
  ffmpeg here lives at `/home/user/bin/ffmpeg` (PATH fix needed for run_demoA.sh).
- Remaining limits: cross-machine mp4 bytes unpinned (x264 variance), no Colab run, no
  follow-through — same as author-time limits.
