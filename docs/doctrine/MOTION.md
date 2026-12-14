# MOTION
### The complete motion reference for this channel
**v2 · 2026-12-08** · every number here measured from four real reels at 8 fps, art band = top 78 % of frame

> This is the single place motion is defined. It supersedes the motion sections of `MOTION-FINDINGS.md` (which remains as the narrative of how the finding was reached, including a correction) and the motion rows of `BUILD-CHECKS.md` (which remains the executable checklist).

---

## 1. The one rule

> **A video is not "has motion". A video is "never fully stops".**

Human vision does not measure average motion. It detects **the moment stillness begins**. Three seconds of unbroken drift reads as "moving", whatever the amplitude. A single 3-second freeze reads as "a picture", whatever came before or after.

So the governing metric is not `mean(motion)`. It is **`max(unbroken_motion)`** — the longest continuous run before the frame fully stops.*

*"Fully" is doing real work in that sentence, and it is exactly where caption motion can lie to you. See §4.

---

## 2. The four reference reels

|  | Circle | **Microwave** | Octopus | Mona Lisa |
|---|---|---|---|---|
| Runtime | 48.6 s | 102.4 s | 65.1 s | 300.5 s |
| Frame | 1080×1920 | 1080×1920 | 720×1280 | 1280×720 |
| Format | vertical S1 | vertical S2 Mid | vertical S2 | landscape M1 |
| Status | ✅ final | review V3 | ✅ approved V11 | ✅ final V3 |

Three vertical reels, one long-form. **Microwave is the reference target.** Circle is the floor you must not drop below. Octopus is the counter-example. Mona Lisa is a different format and is included only so the comparison is complete.

---

## 3. The measured baseline

### Whole-frame continuity

| | Circle | **Microwave** | Octopus | Mona Lisa |
|---|---|---|---|---|
| **Longest unbroken motion** | 7.5 s | **11.0 s** | **0.8 s** | 5.4 s |
| Frames with any motion | 52.3 % | **58.7 %** | 22.9 % | 19.7 % |
| Burstiness (std ÷ mean) | 4.57 | **2.82** | 3.75 | 5.19 |
| Separate holds > 0.5 s | 12 | 13 | 19 | 69 |
| Longest single static hold | **2.5 s** | 4.0 s | **5.0 s** | **6.5 s** |
| Holds over 2 s | **1** | 6 | 9 | **54** |
| Static share | 37.6 % | **30.4 %** | 62.7 % | **77.1 %** |
| Dead slides (art **and** caption inert) | 31.4 % | **15.4 %** | 25.0 % | **61.7 %** |

### Art-band only — the honest test

Captions excluded, so caption motion cannot flatter the score.

| | Circle | **Microwave** | Octopus | Mona Lisa |
|---|---|---|---|---|
| **Longest unbroken ART motion** | 3.9 s | **11.0 s** | **1.9 s** | 5.4 s |
| Art moving | 49.5 % | **61.0 %** | 23.5 % | 20.5 % |
| Art inert, total | 42 % | 32 % | **58 %** | **79 %** |

### Caption-band

| | Circle | **Microwave** | Octopus | Mona Lisa |
|---|---|---|---|---|
| Caption live | 49.7 % | 21.8 % | 13.5 % | 16.3 % |
| **Longest unbroken CAPTION motion** | 6.6 s | 9.9 s | **0.5 s** | 5.6 s |

---

## 4. Caption motion is a bypass — and the data says so twice

The tempting read of the table above is: *"run captions over static art and the static problem is solved."* Two measurements kill that.

### (a) Only one reel actually does it

Art-frozen-but-caption-live, per reel:

| | share |
|---|---|
| Circle | **4.1 %** |
| Microwave | 0.1 % |
| Octopus | 0.0 % |
| Mona Lisa | 0.7 % |

**Circle is the only reel covering for dead art with live captions.** Microwave — the reel that reads best — has captions live just 21.8 % of the time and 11.0 s of unbroken *art* motion. Its continuity is earned by the illustration, not borrowed from the text.

### (b) More caption motion correlates with *worse* motion

| | longest ART run | caption changes |
|---|---|---|
| Microwave | **11.0 s** | **7.6 %** |
| Circle | 3.9 s | **56.8 %** |
| Octopus | 1.9 s | 18.8 % |
| Mona Lisa | 5.4 s | 19.7 % |

The reel with the most caption motion has the second-worst art continuity. On this channel **text motion and art motion are substitutes, and art motion wins.**

### Why a caption can never be the fix

1. **It hides the problem from your own QC.** Measure whole-frame and a moving caption scores a dead shot as alive. That is why §3 has an art-band-only table.
2. **It doesn't carry the mechanism.** The standing rule is *motion should explain the causal story*. A drifting caption explains nothing. In an explainer, a beat where only the caption moves is a beat where nothing is being explained.
3. **It repeats.** One caption-over-still beat is forgiven. Nine is a pattern, and the pattern is "slideshow with subtitles."
4. **It caps the ceiling.** Captions can never show *how* something works. A channel leaning on captions stays a channel that describes rather than demonstrates.

> **Caption motion buys time. Art motion earns the beat.**

### When the bypass is legitimate

| Use it | Don't |
|---|---|
| Establishing plate | A mechanism beat |
| Document, map, archival insert | Anything whose job is to show *how* |
| Where the art's job is to **sit and be read** | Where the art's job is to **demonstrate** |
| Ceiling: **≤ 50 % of art-inert time** | Covering *all* of the stillness |

---

## 5. Three motion grammars

Same volume of motion, three completely different shapes. All three average ≈2.0 mean-diff — **quantity is not the variable.**

### Circle — "always faintly alive"
```
█████████░░████████████░░██████████████░░█████████░░██████████
        0.9s        1.1s           0.8s        1.2s
```
- 52.3 % moving, longest run 7.5 s, art-band 3.9 s
- 12 short holds averaging 1.4 s
- Highest burstiness (4.57) but the gaps are short, so it reads as breathing
- **Weakness:** the weakest art continuity of the two good reels; its legibility depends on captions firing 140 times a minute

### Microwave — "sometimes still, never silent"
```
████████████████████████████████████████████████████████████████
                  (one unbroken run: 11.0 s)
```
- **11.0 s unbroken art motion** — the only reel past 7 s
- Smoothest motion (burstiness 2.82), fewest holds over 2 s among the vertical reels... at 6, with Circle at 1
- **This is the target.**

### Octopus — "animate, stop, animate, stop"
```
██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
  ↑ 1.9 s of art motion, then nothing continuous again
```
- 22.9 % moving, **1.9 s** longest art run, **0.8 s** whole-frame
- 19 holds, several 2.5–5.0 s
- **The grammar of a slideshow** — present a plate, hold it, present the next plate

**The paradox that makes it hurt:** Octopus's individual plates are the *best artwork on the channel*. Good art standing still reads as a picture; mediocre art moving reads as video. Octopus is a gallery, not a film.

### Mona Lisa — "a documentary, correctly"
```
█████████░░░░░░░░░░░░░░░░░░░░██████████░░░░░░░░░░░░░░░░░░░░░░░
```
- 5.4 s unbroken art run is genuinely fine for long-form
- But **77.1 % static, 61.7 % dead slides, 54 holds over 2 s, longest hold 6.5 s**
- A 5:00 landscape archival piece has different physics: the viewer sat down on purpose
- **Do not apply the vertical thresholds to this format.** If it is ever cut vertical, rebuild — don't re-crop.

---

## 6. What to change, ranked by cost

| # | Fix | Cost | Fixes | Doesn't fix |
|---|---|---|---|---|
| 1 | **Paper drift** — 2–3 % scale over the shot | 1 keyframe | continuity, dead slides | mechanism |
| 2 | **Caption motion** over a static plate | free | dead slides only | mechanism, art-inert |
| 3 | **Parallax** — paper 1 %, subject 3 % | ~10 min | continuity, dead slides, adds depth | mechanism |
| 4 | **Light sweep** across the paper | ~15 min | continuity, dead slides | mechanism |
| 5 | **Move the mechanism** — separate the parts that explain the causal step | hours | everything | — |
| 6 | **Mascot walk-through** | free | continuity | mechanism; licence blocked, see `FOX-LICENCE.md` |

1–4 and 6 are **anti-static**. 5 is the real one. They are not substitutes: 1–4 stop the frame reading as a still; 5 stops the video reading as a slideshow.

---

## 7. Targets

The hard checks in `BUILD-CHECKS.md` are **floors, set low on purpose** so that your own good work clears them. These are the targets to actually aim at.

| Metric | Floor (H check) | **Target (Microwave)** | Circle | Octopus |
|---|---|---|---|---|
| Longest unbroken motion | ≥ 3.5 s | **≥ 10 s** | 7.5 | 0.8 ✗ |
| Art-band moving | — | **≥ 60 %** | 49.5 | 23.5 |
| Dead slides | ≤ 35 % | **≤ 20 %** | 31.4 | 25.0 |
| Longest static hold | ≤ 3.5 s | **≤ 2.5 s** | 2.5 ✅ | 5.0 ✗ |
| Holds over 2 s | ≤ 4 | **≤ 2** | 1 ✅ | 9 ✗ |
| Static share | ≤ 55 % | **≤ 35 %** | 37.6 | 62.7 ✗ |

---

## 8. How to measure it

```bash
# full check (11 hard, 7 soft) — motion rows are H10 and H11
python3 /home/user/video-analysis/build_check.py your_reel.mp4

# art-band only, captions excluded — the honest continuity test
python3 /home/user/video-analysis/art_motion.py

# whole / art / caption split with the scale-invariant threshold
python3 /home/user/video-analysis/motion_norm.py

# caption plate: height, contrast, cue rate, motion type
python3 /home/user/video-analysis/caption_metrics.py
```

### The measurement trap — read this before adding a metric

The first version of the continuity metric compared frame-to-frame change against a **fixed threshold of 0.25**. That is not scale-invariant, and it produced wildly different answers on identical pixels:

| Circle, longest run | 4 fps | 8 fps |
|---|---|---|
| 64 px | 4.00 s | — |
| 96 px | 4.00 s | 3.75 s |
| 160 px | 7.50 s | 3.88 s |
| 240 px | 4.12 s | — |

With the *old* fixed threshold the same reel scored anywhere from **5.1 s to 25.5 s**. Any motion metric must threshold **relative to the reel's own motion level** (`dif > p90 × 0.15`). This is now enforced in `build_check.py`. **If a motion number changes when you change the sampling resolution, the metric is broken, not the video.**

---

## 9. Summary

> **Motion is not quantity. All four reels average the same mean-diff. What separates them is whether the frame ever fully stops, and for how long at a stretch. Microwave holds eleven unbroken seconds of moving artwork and is fully dead only 15 % of the time. Octopus never manages two seconds and is fully dead a quarter of the time despite having the best illustrations on the channel. Caption motion can disguise the stopping but cannot explain a mechanism, and the reel that reads best is the one that barely uses it.**
