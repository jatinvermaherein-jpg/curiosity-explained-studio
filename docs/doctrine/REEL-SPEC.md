# REEL SPEC
### How a new reel reuses the look of Reel 01 and Reel 04 without editing code
**v1 · 2026-12-08** · `reelforge.py` renders · `extract_spec.py` lifts an existing reel

---

## 1. The problem, and the answer

The original renderers hardcode **one reel's content in Python**: `C=[...]` (captions), `B=[...]` (shot boundaries), and a `scene()` function with 22 `elif i==N:` branches.

That is why *"those scripts change per reel"*. Every new video meant editing code, and it's also why `DUR=102.36` was baked in.

**The fix is to separate the two things that were tangled:**

| | Where it lives now |
|---|---|
| **The look** — palette, type scale, plate geometry, badge, note, crop window, easing, zoom grammar | **`reelforge.py`** — written once, never edited per reel |
| **The content** — beats, captions, which asset, which headline | **`spec.json`** — one file per reel, written by an agent |

```
reelforge.py   +   new_reel.json   +   voiceover.wav   +   artwork/*.png
     ↓                    ↓                  ↓                 ↓
   the look          the beats          the clock         the pictures
                              → final MP4
```

---

## 2. The minimal spec

```json
{
  "title": "octopus hearts",
  "paper_from": "S01-establish",
  "assets_dir": "artwork",
  "foley": [{"t": 12.4}, {"t": 31.0}],
  "beats": [
    { "asset": "S01-establish", "box": [10, 300, 710, 1035], "zoom": [1.15, 1.35],
      "title": ["Tees dil?", "Sab alag kaam."],
      "badge": "JANWAR ENGINEER",
      "caption": "Octopus ke paas teen dil hote hain." },

    { "asset": "S02-gills", "box": [15, 295, 705, 1020], "zoom": [1.2, 1.4], "pan": [0, -10],
      "title": ["Do dil, gills ke liye."],
      "note": "Simplified circulation — not anatomical placement.",
      "caption": "Do dil oxygen wala khoon gills tak le jaate hain." },

    { "asset": "S03-body", "box": [35, 350, 680, 850], "zoom": 1.1,
      "title": ["Teesra.", "Poori body."],
      "mascot": {"x": 90, "y": 700, "h": 285, "row": 6},
      "caption": "Teesra dil poori body tak khoon bhejta hai." }
  ]
}
```

**That's it.** No timecodes. Timings are derived from the VO — see §3.

---

## 3. The VO is the clock

```python
vo_dur = probe_duration("voiceover.wav")
```

Then each beat gets a share of it, proportional to **caption word count** (a longer line gets more screen time — that is a reading-time model, not a guess):

```python
span = vo_dur * beat_words / total_words
```

Rules:
- **`duration` in the spec is advisory.** If it disagrees with the real VO by more than 0.5 s, reelforge prints a warning and **the VO wins.** This is the fix for the hardcoded `DUR=102.36`.
- Need exact control? Put explicit `"in": 12.4, "out": 18.9` on every beat and reelforge uses them verbatim.
- Mixed? Give explicit `in`/`out` on some beats and `weight` on others — `weight` overrides the word-count default.

---

## 4. Every field

### Top level

| Field | Default | Meaning |
|---|---|---|
| `title` | — | label only, appears in logs |
| `size` | `[1080,1920]` | output resolution. **Native render — no upscale.** |
| `assets_dir` | `artwork` | where the PNGs are (relative to the spec) |
| `paper_file` | `shared/paper.png` | **preferred**: a pinned paper texture |
| `paper_from` | — | fallback: crop the paper out of an artwork key |
| `foley` | none | `[{"t": 35.1, "gain": 1.0, "len": 0.1}]` — short noise stings added to the VO. The VO audio itself is never altered. |
| `duration` | VO length | advisory only |

### Per beat

| Field | Example | Meaning |
|---|---|---|
| `asset` | `"S01-establish"` | PNG stem in `assets_dir`. **Missing = loud error naming the path.** |
| `box` | `[10,300,710,1035]` | crop window in **original 720×1280 space** — reelforge scales it |
| `zoom` | `1.2` or `[1.15, 1.37]` | fixed, or `[from,to]` eased across the beat |
| `pan` | `0` or `[0,-10]` | horizontal offset in 720-space |
| `title` | `["Line one"]` or `["Line one","Line two"]` | Lilita One; line 2 is rust `#ad4032` |
| `title_size` | `60` | 720-space size |
| `badge` | `"CLUE #2: CORN"` | sage `#566c5b` pill, y=1000 |
| `badge_y`, `badge_colour` | `1000`, `"#ad4032"` | overrides |
| `note` | `"Conceptual · not to scale."` | small footnote, y=1030 |
| `mascot` | `{"x":90,"y":700,"h":285,"row":6}` | Elara; `row` picks the animation |
| `caption` | `"Teen dil hote hain."` | the plate text. **Fitted height, 84.4 % down.** |
| `caption_size`, `caption_y` | `29`, `1080` | 720-space overrides |
| `in`, `out` | `12.4`, `18.9` | optional explicit timing |

---

## 5. The look is already in the file

These are fixed in `reelforge.py`, taken verbatim from `render_reel.py`:

```python
INK='#302b26'; RED='#ad4032'; SAGE='#566c5b'; PAPER='#f5ead4'
title  : Lilita One, y=145 / y=220, line 2 in RED
badge  : Manrope 600, sage pill, y=1000, text #fff4df
note   : Manrope 20px, #786b59, y=1030
caption: Manrope 600, 29px, plate top y=1080, fits text, wrap 600/720, radius 14
ease   : u*u*(3-2*u)  smoothstep
art    : min-fit into box, clipped by paper, centred, pan applied
```

An agent writing a new spec **cannot drift the look** — the only thing it chooses is content and crop.

---

## 6. Lifting an existing reel into a spec

```bash
python3 extract_spec.py fourth-video/render_reel.py -o specs/microwave.json
```

Reads `C=[...]`, `B=[...]` and every `elif i==N:` block, and emits **23 beats** with asset, box, zoom, pan, title, badge, note and caption.

That file is now the reference for "what a Microwave beat looks like". **Copy its beat shapes, not its content.**

Reel 01 (`typography-v6`) has a different architecture — its beats live inside `frame()` and the artwork comes from `artwork-v4/render_artwork.py`. It isn't auto-extractable yet; read it directly. Note it is **already native 1080×1920**, so it is the better reference for resolution.

---

## 7. Run it

```bash
# 1. assets present?
python3 art_brief.py ../../code/fourth-video/render_reel.py --md   # the contract
python3 keycheck.py artwork/*.png                                  # if you key any

# 2. check the beats look right, cheaply — no full render
python3 reelforge.py reel.json voiceover.wav out.mp4 --stills

# 3. render
python3 reelforge.py reel.json voiceover.wav out.mp4

# 4. gate
python3 build_check.py out.mp4
```

`--stills` writes `qc-beat-NN.jpg` for every beat in about two seconds. **Look at those before spending four minutes on a render.**

---

## 8. What the smoke test proved

A three-beat spec, three placeholder PNGs, a 9 s VO:

```
3 beats · 9.00s · 1080x1920 · 3 assets · scale 1.50
audio mix built
ffmpeg exit 0

17 pass · 1 fail   (only: bitrate 1729 kb/s — flat placeholder art)
loudness  -14.1 LUFS   ✅
motion run  8.8 s      ✅
dead slides 0.0 %      ✅
```

**Loudness passes at −14.1 LUFS** — the check all four real reels fail. The visual language came out intact: Lilita One headline with rust second line, sage badge, small note, fitted caption plate, mascot composited at the right scale.

The one failure is honest: flat placeholder art has almost no detail, so x264 can't spend bits. **Real watercolour and engraving push this past 2290 kb/s** — the original Microwave, rendered from real art, sat at 2293.

---

## 9. What this changes

| Before | Now |
|---|---|
| edit `C`, `B`, `scene()` per reel | write a JSON file |
| `DUR` hardcoded per renderer | read from the VO |
| no audio normalisation | `loudnorm −14 / −1.5` built in |
| 720×1280 then upscale | native 1080×1920 |
| missing PNG = traceback at frame 400 | loud error before frame 1 |
| look drifts per reel | look is fixed in the library |

---

## 10. One line

> **The look lives in `reelforge.py`, the beats live in a JSON spec, and the VO sets the clock — so a new reel is a spec file plus artwork, and the only thing an agent can get wrong is the content, not the craft.**
