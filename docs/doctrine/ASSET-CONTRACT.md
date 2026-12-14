# ASSET CONTRACT
### Every PNG a reel needs, and exactly what it has to do
**v1 · 2026-12-08** · derived from the renderer by `art_brief.py`, not hand-written

---

## 1. The model, confirmed

> **Every reel is built by the agent itself: `generate_image` produces the artwork PNGs, the user supplies the VO, and the renderer composites the two together.**

This is the production loop, and it means **the dangerous step is not the render — it's the image generation.** A bad PNG is discovered at frame 400, after the render has run. The fix is to know, *before generating*, what the renderer will demand of each image.

That's what this document is: the contract.

---

## 2. The hard requirements (from `render_reel.py`)

These are read directly out of the compositing code. Violate any of them and the render either crashes or produces a soft, cropped or mismatched frame.

### (a) Size, and headroom above everything else

```python
box = (10, 300, 710, 1035)      # 700 × 735 px — the typical window
scale = min(bw/pic.width, bh/pic.height) * zoom
```

The renderer does `scale = min(...)`, so **larger images are fine and smaller ones are upscaled.** The crop box is **700 × 735** and the zoom range peaks at **1.52×**.

**Minimum safe size: 700 / 1.0 = 700 px wide × 735 px tall.**
**Recommended: 1600 × 1680** — i.e. 2× the window — because:
- the peak zoom is 1.52×, and
- you are currently rendering at 720×1280 and upscaling, so an image only needs to satisfy the 720-space window *if you keep that upscale*.

> **If you take the native-1080 upgrade** (`PRODUCTION-CODE.md` §6), every window grows by 1.5×: **1050 × 1103 px**. Then the minimum source is 1050 px wide and **2400 × 2520 recommended**. Decide this before you generate a batch, because it's the one thing you cannot fix afterwards.

**Aspect is not enforced** — `scale = min()` letterboxes rather than stretches. But every crop is roughly **0.95 : 1 to 1 : 1** (700 wide × 735 tall). Generate square-ish. Do not generate 16:9 — it will be pillarboxed with paper showing.

### (b) Focal subject inside 35–55 % of width, 20–85 % of height

Every crop box starts at `y ≈ 280–350` and ends at `y ≈ 1020–1045`, out of 1280. **So the top 22–27 % and bottom 18 % of the source are never shown** at typical zoom.

Draw the subject **centred, with a generous margin** — if the top of a head or a foot sits in the outer 20 %, it will be cropped off at 1.4× zoom. This is the single most common generation error.

### (c) Quiet zones — the renderer draws over the image

Fixed overlays sit at fixed coordinates, **in the same 720×1280 space as the crop box**:

| Overlay | Position (720-space) | Therefore in source-image space |
|---|---|---|
| Headline / title | y ≈ 110–230 | keep **top 10 %** quiet |
| Badge | y ≈ 1000–1015 | keep **≈ 94 % height** quiet |
| Note (footnote) | y ≈ 1024–1050 | keep **bottom 3 %** quiet |
| **Caption plate** | **y = 1080 → 1080+h** | **outside the crop box entirely** ✅ |
| Elara mascot | x ≈ 70–110, y ≈ 615–743 | **left edge, mid-lower** — leave breathing room if the scene calls for her |

**Good news:** the caption plate starts at y=1080 and the crop box ends at y≈1035, so **the caption can never cover artwork.** That is deliberate design — the caption has its own reserved band.

### (d) Background: warm ivory, not white

The base ground is a **crop of another artwork plate** (`A09-kernel-macro`) stretched to full frame. Any paper showing around a composited image is that texture.

**So:** generate assets on **warm ivory `#F5EAD4`-family ground**, not pure white. White will key out to nothing and show a hard edge against the paper texture.

> ⚠️ **But** `BUILD-PIPELINE.md` §C3 describes white-key compositing from your earlier workflow. **These are two different compositing modes.** See §4.

### (e) No text, ever

```python
# Clear engineering-test labels; final captions are added below.
```

The renderer draws all text itself. **Any lettering inside a generated asset will sit under, beside, or fight the real typography.** Reject the asset.

---

## 3. The asset contract — Microwave, derived

`art_brief.py` reads the renderer and emits this. **20 scenes, 14 unique assets.**

| Asset | Uses | Crop windows (720×1280) | Zoom | Requirement |
|---|---|---|---|---|
| `A01-workshop-wide` | 1 | 20,285→700,1020 | 1.15–1.37 | wide establishing; centred subject |
| `A02-percy-identity-bench` | 1 | 15,290→705,1040 | 1.32–1.40 | **hard crop** — face must survive 1.4× |
| `A03-percy-question-pose` | 2 | 10,300→710,1035 · 15,290→705,1035 | 1.35–1.44 | **two crops** — must read both ways |
| `A04-pocket-candy-clue-v2` | 1 | 15,295→705,1020 | 1.22–1.34 | prop-centred |
| `A05-soft-candy-macro` | **3** | 180,350→680,850 · 35,350→365,720 · 200,415→625,770 | 1.00–1.10 | **three very different windows**, incl. a narrow 330 px left-column crop |
| `A06-magnetron-rig-master` | 1 | 20,280→700,1035 | 1.18–1.28 | component clarity |
| `A08-corn-experiment-bench` | 1 | 10,300→710,1035 | 1.25–1.38 | bench scene |
| `A11-egg-experiment` | 1 | 15,300→705,1030 | 1.25–1.38 | bench scene |
| `A12-colleague-aftermath` | 1 | 10,300→710,1035 | 1.32 | single pose |
| `A13-food-moisture-cutaway` | 1 | 10,320→710,1030 | 1.22–1.32 | **cutaway diagram** |
| `A15-team-oven-development` | 1 | 10,300→710,1035 | 1.35–1.41 | group scene |
| `A16-early-radarange-master` | 2 | 100,305→620,1040 · 270,300→680,1025 | 1.05–1.17 | **two crops**, one narrow 410 px |
| `A17-radarange-human-scale` | 1 | 10,290→710,1040 | 1.14–**1.52** | **pull-back shot** — needs a human figure for scale |
| `A18-closing-investigation-desk` | 3 | 10,300→710,1035 · 25,345→695,1030 · 5,295→715,1045 | 1.15–1.20 | **three crops, almost full-bleed** |

### The three lessons in that table

1. **`A05-soft-candy-macro` is used three times in wildly different windows**, including a **330 px-wide left column**. A macro of a single candy bar must still be legible when cropped to a narrow vertical strip. Generate it **taller than wide** with the subject on the centre line.
2. **`A17-radarange-human-scale` has a 1.52× pull-back.** It's a *scale* shot — the whole point is the human next to the machine. If you crop the human out at generation time, the shot is dead.
3. **`A18-closing-investigation-desk` appears three times, twice near full-bleed** (5,295→715,1045 uses 710 of 720 px). It is the closing image and the visual anchor. Generate it **wide and detailed** — it will never be cropped for you.

### Regenerate this table for any reel

```bash
python3 art_brief.py path/to/renderer.py --md
```

**Run this before generating a single image.** It tells you the contract; generating without it is guessing.

---

## 4. Which compositing mode are you in?

The two workflows in the docs are genuinely different, and picking the wrong one wastes a batch.

| | **White-key mode** | **Full-plate mode** |
|---|---|---|
| Where it's documented | `BUILD-PIPELINE.md` §C3 | `render_reel.py` `art()` |
| How it works | generate on white → `alpha = clip((230 - min(R,G,B))*12)` → paste RGBA onto stage | generate a full scene → `min()`-fit into a box → paste as opaque RGB |
| Asset type | isolated organ, prop, molecule | full illustrated scenes |
| Risk | halos, eaten pale tissue | mismatch at the box edge |
| Used for | mechanism inserts, cutaways | person, bench, room, wide establishing |

**`render_reel.py` uses full-plate RGB, not keying.** It does no alpha work in `art()` — images are pasted opaque into a clipped box. So:

> **For a reel built on `render_reel.py`, generate complete scenes with warm-ivory grounds, not isolated objects on white.** Use white-key assets only for the insert/cutaway shots that `BUILD-PIPELINE.md` describes, and only if your renderer keys them.

Getting this backwards is the most expensive mistake available: a batch of white-background cutouts is useless in full-plate mode, and a batch of full scenes can't be layered.

---

## 5. Stills that must carry a beat

Three assets in Microwave are held for a whole beat with **no diagram, no insert and no character** — they are the ones that produced the dead-slide problem:

| Asset | Held | Motion available in code |
|---|---|---|
| `A05-soft-candy-macro` | ~3 s | zoom only |
| `A13-food-moisture-cutaway` | ~3 s | zoom only |
| `A18-closing-investigation-desk` | ~4 s (twice) | zoom only |

A slow zoom on a still is the *weakest* form of motion. Per `MOTION.md` §6, these shots need one of: paper drift, parallax between foreground and background, or a light sweep.

**Generation implication:** an image intended for a long hold should be generated with **clear foreground/background separation** so parallax is possible. A flat, single-plane illustration can only be zoomed.

---

## 6. Generation checklist

Before you call `generate_image`:

- [ ] Ran `art_brief.py`, so you know the crop windows and peak zoom
- [ ] Size ≥ **1050 × 1103** (or 700 × 735 if staying at 720-vertical)
- [ ] Square-ish aspect, not 16:9
- [ ] Subject inside the **central 35–55 % of width**
- [ ] Nothing important in the outer 22 % top / 18 % bottom
- [ ] Top 10 % quiet (headline), bottom 3 % quiet (note)
- [ ] Left mid-lower clear if Elara appears in that scene
- [ ] Warm ivory ground, **or** pure white **only** if the renderer keys it
- [ ] **Zero text, lettering, labels or borders**
- [ ] For long-hold shots: distinct foreground and background planes
- [ ] Declared the art family per `ART-STYLE.md` §7

After:

- [ ] Contact sheet → `read_file` → inspect
- [ ] Anatomy check against a reference
- [ ] Crop-test at **both** zoom extremes before accepting
- [ ] Seen on the intended parchment ground, not on white

---

## 7. One line

> **Before generating anything, run `art_brief.py` against the renderer: it lists every PNG, every crop window and every zoom, so you know a macro needs to survive a 330 px vertical strip and a scale shot needs its human — and since `render_reel.py` pastes opaque RGB, those assets are warm-ivory scenes, not white cutouts.**
