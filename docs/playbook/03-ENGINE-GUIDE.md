# 03 — Engine guide: using each tool correctly
Status tags: [V] verified by me in this repo/sandbox · [D] from repo docs, not re-run · [U] unverified. Re-check against current main.
## Remotion kit (React → frames)
- Time comes only from `useCurrentFrame()`; no `Date.now`, no `Math.random` (use a seeded function of frame). Composition length derives from the spec/VO, never a constant [V: Root.tsx hard-coded 2133].
- Camera and depth: one full-frame wrapper per depth group; set transform on the wrapper, position sprites inside it [V: sprite-local transforms inverted parallax]. Overscan margin = |max shift| + safety; assert it.
- Frame 0: no opacity ramps from 0 on the first beat; title/caption/plate settled. Check frame 0 and each seam's first frame.
- Assets: resolve by exact name; throw on missing; `--allow-placeholders` is the only escape [V]. Fonts: await load or fail; never `.catch(()=>{})`.
- Render flags that matter: `--browser-executable`, `--concurrency 1` on 1–2 vCPU, fixed `--fps`; hash the PNG frames when you need cross-host proof [V: Demo A cross-host identical].
## reelforge (Python assembler)
- `audio_mix` is NOT a passthrough: it downmixes to mono, clips at ±0.97 and requantises (≤1 LSB at VO-like peaks) and `render()` defaults `loudnorm=True` → pass `--no-loudnorm` (or make it opt-in); the user's VO must stay byte-identical, so mux the original WAV when there is no foley [V].
- Content defaults (tail text, formulas) must come from the spec; remove engine-side defaults [V].
- Unknown transition silently crossfades [V] → make it raise. Timing without explicit in/out is split by caption word count [V]; prefer word-aligned in/out from `vo-words.json`.
- Never run `gen-spec.py` in a production folder without `--out` [V].
## Motion kernel (ADR-0016 / ADR-0021)
- One projection function for every vertex and shadow; poses are pure functions of θ (or t). No hidden state.
- Gear mesh needs an assembly phase: `φ = μ·(1+Ni/Nj) + π − π/Nj` (μ = centre-line angle driver→driven); a half-tooth error overlaps 0.57–0.80 module [M]. Verify with a polygon interpenetration test over a full revolution.
- Crank-slider: kernel puts the slider on the pin's side at φ=0. For a slider to the left with the pin turning with θ, evaluate at φ = θ+π, pin = r(cosθ, sinθ), piston = −x(φ). Test: rod length = l for every θ [M].
- Page/sheet textures: draw **every row** of the grid, not one full-height quad per strip (−6 % speed, UV error 70→2.6 texels) [M]. For exactness use perspective-correct interpolation (WebGL `w` = view depth) [M].
## ManimCE 0.22.1 (illustration/science layers)
- Install: pip + system `libpango1.0-dev libcairo2-dev pkg-config` (+ `dvisvgm` for MathTex) [M]. Python ≥ 3.11. Licence MIT [V].
- Parts by id (`SVGMobject.id_to_vgroup_dict`), never `svg[i]`; id groups are views — remove by member identity [M]. Squash/stretch as geometry (restore + stretch about the contact point); easing inside pure `pose(t)`; `rate_func=linear` [M].
- Export: `--format=png-sequence` (not `png`) + `--transparent` → **premultiplied** alpha; declare it in `layer.json` [M]. mp4: ffmpeg `-threads 1 -x264-params threads=1:sliced-threads=0`.
## FFmpeg / audio
- Stream copy for assembly; re-encode once. Half-open frame ranges `[from,to)` for segments [D: Arena MK-5b]. 4 s tail pad after the last word; never cut speech with `-t`. VO checksum before/after every mux (`audio-verify.py`).
- Loudness gate: VO is waived by design; print the waiver, do not hide it.
## Benchmarks / GPU
- Same-machine comparisons only; report host, version, run count, p95. PixiJS: defer on CPU lanes (−41 % fps, +49 % PSS) [M]; revisit with a GPU lane.
## Python tooling habits
`argparse` with required `--out`; no module-level side effects; no absolute paths; seeded RNG (`numpy.random.default_rng(seed)`); write hashes next to outputs; one `main()`.
