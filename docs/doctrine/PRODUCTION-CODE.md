# PRODUCTION CODE
### What's in the real pipeline — and what the source code corrected
**v1 · 2026-12-08** · from `Reel01-and-Microwave-All-Code-Dependencies.zip` (4.2 MB, 105 files, 19 scripts, all compiling)

---

## 1. What arrived

| | |
|---|---|
| Python scripts | **19** — all compile clean |
| Lines of code | 1,817 |
| Fonts | **24 files** incl. all six + OFL notices |
| Captions | `captions.json`, `captions.srt`, `captions-v3.json`, `captions-v3.srt` |
| Transcripts | `transcript.json` |
| Notes/plans | `PROJECT_NOTES.md` ×3, `LOCKED_PRODUCTION_PLAN.md`, `EDIT_NOTES.md`, `FONT_GUIDE.md` ×2 |
| Audit | `IMPORT-AUDIT.json`, `RECOVERY-MANIFEST.json`, `SHA256SUMS.txt` |
| **Missing** | **all artwork PNGs, all WAVs, all MP4s** — by design |

**This closes the biggest gap in the agent pack.** Before: "here's a spec, go write a renderer." Now: "here's the code that actually made the reels."

---

## 2. The two entry points

```
REEL 01  (Circle)
  first-video/typography-v6/render_typography.py
    → imports artwork-v4/render_artwork.py
      → imports cinematic/render_film.py
  also: editorial-v7/render_editorial.py, dossier/render_dossier.py, render.py

MICROWAVE  (Reel 04)
  fourth-video/render_v3_full.py
    → render_v2.py + physics_v5.py
      → render_reel.py + physics_v3.py
        → motion_test.py
  full V3 replaces only 55.64–66.34 s with the final physics insert
```

---

## 3. What the source code corrected

The code is the authority. Four of my measured values were wrong, and one finding is new and important.

### (a) The caption plate is much smaller than I said — I measured a bounding box

**Real code** (`render_reel.py:41-51`):

```python
size=29; f=font(size,'Manrope.ttf')
... if f.getlength(n)>600: ls.append(cur); cur=word      # 600px wrap
y=1080; h=len(ls)*38+28
ImageDraw.Draw(im).rounded_rectangle((40,y,680,y+h),14,fill=INK)
```

| Property | **Real value** | What I wrote | Correction |
|---|---|---|---|
| Plate top | **1080 / 1280 = 84.4 %** | 84 % | ✅ correct |
| Plate height (1 line) | 66 px = **5.2 %** | 7 % | overstated |
| Plate height (2 lines) | 104 px = **8.1 %** | 7 % | understated |
| Horizontal inset | 40 px = **5.6 %** | 6 % | ✅ close |
| Corner radius | **14 px @720 = 1.1 %** | 14 @1920 | wrong basis |
| Text size | **29 px @720** | 33–36 @1080 | wrong basis |
| Wrap width | **600 px = 83 % of 720** | — | new |
| Line height | **38 px (1.31×)** | — | new |

**I measured a bounding box and called it the plate.** The plate is fitted to its text: 5.2 % for one line, 8.1 % for two. That is *better* design than a fixed 7 % band — it never has dead space. **`CAPTIONS.md` is corrected.**

### (b) The palette hex values were wrong

Code values, exact:

```python
INK='#302b26'; RED='#ad4032'; SAGE='#566c5b'; PAPER='#f5ead4'
```

| | My measurement | **Real hex** | Verdict |
|---|---|---|---|
| Paper | `#FAE6D2` | **`#F5EAD4`** | ✗ I sampled a lighter frame; real paper is warmer/darker |
| Ink | `#2F2619` | **`#302B26`** | ✗ |
| Rust | `#873C23` | **`#AD4032`** | ✗ **I underestimated saturation badly** — real accent is much more vivid |

`PAPER='#f5ead4'` is a *base image* (`A09-kernel-macro.png` cropped and stretched), so the on-screen paper varies with artwork. But the **nominal constants are these**, and any new asset should be built to them. **`ART-STYLE.md` is corrected.**

There is also a **SAGE `#566c5b`** — a muted green used for badges — that I never detected at all.

### (c) NEW AND IMPORTANT: the reel is built at 720×1280 and upscaled

**`render_v2.py:80`** — the actual ffmpeg call for the approved Microwave reel:

```python
'-s','720x1280','-r','30','-i','-',
'-vf','scale=1080:1920:flags=lanczos',
'-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p',
'-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart'
```

**Frames are rendered at 720×1280, then Lanczos-upscaled to 1080×1920.** Every layout constant above is in 720-space.

This matters because:
1. **It's why Microwave is only 2293 kb/s** — the bitrate floor passes by 3 kb/s. An upscaled 720p source cannot hold 1080p detail, so x264 has nothing to spend bits on.
2. Your own style guide warns: *"Do not silently upscale and call it native 1080p."* The code does exactly that upscale — visibly, in the ffmpeg args.
3. **The fix is free:** render at `-s 1080x1920` and multiply every layout constant by 1.5. Same code, native detail, real bitrate.

I did this in `render_reference.py` — it renders native 1080×1920 and the checker reports **2579 kb/s**. **That is a genuine, cheap upgrade available to every future reel.**

### (d) The duck-typed monkey-patch

`render_v2.py` rewrites `render_reel.scene` at runtime and re-binds its helpers (`v.R`, `v.FPS`, `v.art`), then re-hooks imports. This is why your `memory.md` says *"V11 imports V10/V9/V8/V5/V7/V4/V3 modules — import order matters because bookends are overridden at runtime."* Now the reason is visible in code.

---

## 4. What this means for the agent pack

| Question | Before this ZIP | Now |
|---|---|---|
| Can an agent build a reel? | Only with its own renderer | **With the channel's actual renderer** |
| Does it have the fonts? | No — fetch from Google | **Yes, 24 files with OFL** |
| Is the palette known? | Approximated | **Exact hex, in code** |
| Are timings known? | No | **Per-beat `C[]` and `B[]` arrays for Microwave** |
| Can it match the look? | No | **Structurally yes; still needs artwork** |

### The one thing still missing: artwork

`render_reel.py` expects these 14 PNGs in `fourth-video/artwork/`:

```
A01-workshop-wide          A02-percy-identity-bench   A03-percy-question-pose
A04-pocket-candy-clue-v2   A05-soft-candy-macro       A06-magnetron-rig-master
A08-corn-experiment-bench  A09-kernel-macro           A11-egg-experiment
A12-colleague-aftermath    A13-food-moisture-cutaway  A15-team-oven-development
A16-early-radarange-master A17-radarange-human-scale  A18-closing-investigation-desk
```

plus `voiceover.wav`, `voiceover-mix.wav`, and `shared/elara/spritesheet.webp` (**the Elara mascot is used in the approved Microwave reel** — see `FOX-LICENCE.md`; that licence question is live, not theoretical).

**Why they're absent:** the scripts load images at *import time*, so a missing PNG crashes before `main()`. You cannot honestly claim "render-tested" without the media. The ZIP's own README says so.

---

## 5. To make it run

```bash
python -m venv .venv && source .venv/bin/activate
python -m pip install Pillow numpy imageio-ffmpeg scipy opencv-python

# restore media to original paths:
#   fourth-video/artwork/*.png  (14 files, list in §4)
#   fourth-video/voiceover.wav, voiceover-mix.wav
#   fourth-video/shared/elara/spritesheet.webp
#   first-video/  artwork + voiceover.wav + cinematic audio mix

python fourth-video/render_v3_full.py
```

**Note:** `requirements-*.txt` in the ZIP are *inferred and unpinned* — not a recovered environment. Pin them after your first successful render.

---

## 6. Recommended next change to the channel

**Render native 1080×1920.** It is a one-line change per renderer and every layout constant scaled by 1.5:

```python
# 720-space → 1080-space
W,H        = 720,1280   →  1080,1920
caption y     1080      →  1620
plate box     40,680    →  60,1020
wrap width    600       →  900
text size     29        →  43.5  (use 43 or 44)
line height   38        →  57
radius        14        →  21
```

And in ffmpeg, drop `-vf scale=1080:1920` and use `-s 1080x1920` on the input.

Result: native detail, bitrate well above the floor, and the "do not silently upscale" rule finally satisfied.

---

## 7. One line

> **The real code says the reel is drawn at 720×1280 and upscaled, with paper `#f5ead4`, ink `#302b26`, rust `#ad4032`, sage `#566c5b`, and a caption plate that is 5.2 % tall for one line and 8.1 % for two at 84.4 % down the frame — which corrected four of my measurements and revealed a free 1080p upgrade that every future reel should take.**
