# WHY ONE READS AS VIDEO AND ANOTHER AS SLIDES
### A measured account, and why captions are a bypass — not a fix

**Measured 2026-12-08** · four real files · 8 fps sampling · art zone = top 78 % of frame, caption zone = bottom 22 %

> **CORRECTION, same day.** Two numbers in the first version of this page were wrong. "Longest continuous motion run" was thresholded at a fixed 0.25, which is not scale-invariant: Circle scored anything from **5.1 s to 25.5 s on identical pixels** depending on sampling. Re-measured with a threshold relative to each reel's own motion level (`> p90 × 0.15`), the corrected values are **Circle 7.5 s, Microwave 11.0 s, Octopus 0.8 s** — and Octopus now correctly *fails* the check instead of "barely passing". Table in §2 is updated; §4 onward is re-based on the corrected numbers.

---

## 1. The puzzle

Circle and Microwave feel like video. Octopus does not — despite Octopus having the best artwork of the three.

The obvious hypothesis is "Octopus has less motion." **That hypothesis is false.**

| Whole-frame motion (mean abs frame diff) | |
|---|---|
| Circle | 2.01 |
| Microwave | 2.01 |
| Octopus | 1.91 |

All three are within 5 % of each other. **Octopus does not have too little motion. It has motion of the wrong shape.**

---

## 2. The real variable: continuity

| | Circle | Microwave | Octopus |
|---|---|---|---|
| **Longest continuous motion run** | 7.5 s | **11.0 s** | **0.8 s** |
| Frames where anything moves | 52.3 % | **58.7 %** | **22.9 %** |
| Burstiness (std ÷ mean of motion) | 4.57 | **2.82** | 3.75 |
| Separate static holds > 0.5 s | 12 | 13 | **19** |
| Longest single static hold | **2.5 s** | 4.0 s | **5.0 s** |

**Circle holds unbroken motion for 7.5 seconds. Microwave for 11. Octopus manages 0.8.**

That is the whole difference. Not quantity — **duration of unbroken life.**

### Why this is the right variable

Human vision does not measure average motion. It detects **the moment stillness begins.** A single 3-second freeze registers as "this is a picture now," regardless of how much moved before or after it. Three seconds of continuous drift registers as "this is moving," regardless of how little changed.

So what matters is not `mean(motion)` but `max(unbroken_motion)` — and that is exactly where Octopus collapses.

---

## 3. Three different motion *shapes*

Same volume, three completely different grammars.

### Circle — "always faintly alive"
```
█████████░░████████████░░██████████████░░█████████░░██████████
        0.9s        1.1s           0.8s        1.2s
```
- 52.3 % of frames carry motion; 12 short holds averaging **1.4 s**
- Longest unbroken run 7.5 s — the gaps are short, so it reads as breathing rather than stopping
- Burstiness 4.57 — the highest of the reels, but the *gaps are short*

### Microwave — "sometimes still, never silent"
```
████████████████████████████████████████████████████████████████
              (art stops, captions keep moving)
```
```
████████████████████████████████████████████████████████████████
                  (one unbroken run: 11.0 s)
```
- **11.0 s of unbroken art motion** — the only reel whose art holds past 7 s
- Burstiness **2.82, the smoothest of the reels**
- Art moves 61.0 % of the runtime and the frame is fully dead only 15.4 % of the time
- **Note:** it achieves this *without* much caption motion (captions live 21.8 %). Its continuity is art-driven, not caption-driven.

### Octopus — "animate, stop, animate, stop"
```
██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
  ↑ 1.9 s, then nothing continuous for the rest of the reel
```
- Only 22.9 % of frames move
- **19 separate holds**, several 2.5–5.0 s
- Longest unbroken art motion: **1.9 s**. Whole-frame: **0.8 s**
- This is the *grammar of a slideshow* — present a plate, hold it, present the next plate

**The paradox that makes it hurt:** Octopus's individual plates are better artwork than either other reel. Good art standing still reads as a picture. Mediocre art moving reads as video. Octopus is a gallery, not a film.

---

## 4. Captions: a bypass, not a fix

This is the part that needs saying plainly, because the numbers invite a wrong conclusion.

The corrected cross-tabulation (art band vs caption band, per frame) is the honest version of the caption-bypass question:

| | art live | caption live | **both inert** | art frozen + caption live | caption frozen + art live |
|---|---|---|---|---|---|
| Circle | 49.5 % | 49.7 % | 31.4 % | 4.1 % | 11.1 % |
| Microwave | 61.0 % | 21.8 % | **15.4 %** | 0.1 % | **52.1 %** |
| Octopus | 23.5 % | 13.5 % | 25.0 % | 0.0 % | 28.7 % |
| Mona Lisa | 20.5 % | 16.3 % | **61.7 %** | 0.7 % | 7.1 % |

Only **Circle** actually uses caption motion to cover for static art (4.1 %). Microwave's captions are live just 21.8 % of the time — its continuity comes from the illustration. The tempting conclusion is still: *"run captions over static art and the static problem is solved."*

**It is not. Captions rescue the frame; they do not rescue the explanation.**

### Why caption motion is a legitimate bypass

- It genuinely prevents the "this is a still image" read.
- It is free — no new artwork, no rigging.
- It matches how the platform is consumed (muted, caption-driven).
- On a *frozen establishing plate*, a live caption is the correct craft answer.

### Why it is not a fix

1. **It hides the problem from your own QC.** If you measure whole-frame motion, a moving caption makes a dead shot score as alive. You stop seeing the failure. That is why the honest test excludes the caption band entirely (§5).
2. **It does not carry the mechanism.** Your own style rule is *"motion should explain the causal story."* A drifting caption explains nothing. In an explainer channel, a beat where only the caption moves is a beat where **nothing is being explained** — you have replaced explanation with narration-over-a-picture.
3. **It repeats.** A viewer forgives one caption-over-still beat. Nine of them (Octopus) is a pattern, and the pattern is "slideshow with subtitles."
4. **It caps your ceiling.** Caption motion cannot show a mechanism. Only art motion can. A channel that leans on captions will forever be a channel that *describes* rather than *demonstrates* — which is precisely the gap between you and the visual-first explainers that get 5× the views.

### The correct framing

> **Caption motion buys you time. Art motion earns the beat.**

Use it deliberately:
- ✅ On an establishing plate, a document insert, a map — where the art's job is to *sit* and be read.
- ❌ On a mechanism beat — where the art's job is to *show how something works*.

A useful ratio from your own good work: Microwave spends about half its art-inert time covered by captions and still lands 15.4 % true dead slides. That is the model — **captions covering roughly half the stillness, not all of it.**

---

## 5. The measurement that can't be gamed

Strip the caption band out. Count only the art.

| | Circle | Microwave | Octopus |
|---|---|---|---|
| **Art zone moving** | 57.7 % | **68.5 %** | **41.9 %** ⚠ |
| **Longest unbroken ART motion** | 3.9 s | **11.0 s** | **1.9 s** ⚠ |
| **Art-inert total** | 20.5 s (42 %) | 32.2 s (32 %) | **37.8 s (58 %)** ⚠ |
| True dead slides (art **and** caption inert) | 31.4 % | **15.4 %** | 25.0 % |

**Octopus shows moving artwork for 23.5 % of its runtime, and never for more than 1.9 seconds at a stretch. Circle manages 3.9 s. Microwave holds moving artwork for eleven unbroken seconds.**

That is the finding, with captions removed from the equation.

---

## 6. What to change, ranked by cost

| # | Fix | Cost | Fixes | Doesn't fix |
|---|---|---|---|---|
| 1 | **Paper drift** — 2–3 % scale over the shot, whole duration | 1 keyframe | H10, H11 | mechanism |
| 2 | **Caption motion over static plates** | free | H11 only | mechanism, art-inert |
| 3 | **Parallax** — paper layer 1 %, subject 3 % | ~10 min | H10, H11, and adds depth | mechanism |
| 4 | **Light sweep** across the paper | ~15 min | H10, H11 | mechanism |
| 5 | **Move the mechanism** — separate the parts that explain the causal step | hours | everything | — |
| 6 | **Elara walking across the frame** | free | H10, H11 | mechanism; and see `FOX-LICENCE.md` |

Fixes 1–4 and 6 are **anti-static**. Fix 5 is the real one. They are not substitutes for each other: 1–4 stop the frame reading as a still, 5 stops the *video* reading as a slideshow.

---

## 7. The two new hard checks

| Check | Threshold | Circle | Microwave | Octopus |
|---|---|---|---|---|
| **H10** longest continuous motion run | ≥ 3.5 s | 7.5 ✅ | 11.0 ✅ | **0.8 ✗** |
| **H11** dead slides (art + caption both inert) | ≤ 35 % | 31.4 ✅ | 15.4 ✅ | 25.0 ✅ |

Both are set **generously on purpose** — they are floors that your own good work clears by 4–5×, not targets. Octopus technically passes both, which is honest: Octopus's problem is not that it fails these two numbers, it's that it fails **H5/H6/H7** (longest hold, holds over 2 s, static share) while *also* having the weakest art continuity.

### The numbers actually worth aiming at

| Metric | Floor (H-check) | **Target (Microwave)** |
|---|---|---|
| Longest continuous motion run | ≥ 3.5 s | **≥ 10 s** |
| Art zone moving | — | **≥ 65 %** |
| Dead slides | ≤ 35 % | **≤ 20 %** |
| Longest static hold | ≤ 3.5 s | **≤ 2.5 s** |
| Holds over 2 s | ≤ 4 | **≤ 2** |

---

## 8. One-line summary

> **Video is not "has motion". It is "never fully stops." Microwave goes eleven seconds without stopping; Octopus never manages two. Captions can hide the stopping, but they cannot explain a mechanism — so use them to buy time on plates, and move the actual parts wherever something needs to be shown.**
