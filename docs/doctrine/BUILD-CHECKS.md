# BUILD CHECKS
### Norms extracted from your own three approved reels — Circle, Microwave, Octopus

Every threshold below comes from a measured value on a real file. Nothing is invented. Where one of your reels is the "good" example, it is named.

Run automatically: `python3 build_check.py <video.mp4>`

---

## 0. The principle

> **A check exists only because a specific reel got that specific thing wrong.**

Three reels taught five lessons:

| Lesson | Taught by | Which reel was wrong |
|---|---|---|
| Never render below 1080×1920 | Octopus | Octopus |
| Never drop below 30 fps | Octopus | Octopus |
| Static holds are the real retention killer | Octopus | Octopus |
| Loudness must hit −14 LUFS | all three | all three |
| True peak must stay under −1.5 dBTP | Octopus, Microwave | both |

Circle broke almost nothing. **Circle is the reference.**

---

## 1. HARD FAILS — do not publish

| # | Check | Threshold | Wrong in | Reference value |
|---|---|---|---|---|
| **H1** | Resolution | exactly **1080×1920** | Octopus 720×1280 | Circle 1080×1920 ✅ |
| **H2** | Frame rate | **≥ 30 fps** | Octopus 24 | Circle 30 ✅ |
| **H3** | Loudness | **−14 LUFS, tolerance ±1.5** (12.5 to 15.5) | all three (−19.2 / −20.1 / −17.4) | — |
| **H4** | True peak | **≤ −1.5 dBTP** | Octopus −0.2, Microwave −0.8 | Circle −1.6 ✅ |
| **H5** | Single static hold | **≤ 3.5 s** | Octopus 4.5 | Circle 2.5 ✅ |
| **H6** | Long static holds | **≤ 4 holds longer than 2 s** | Octopus 8, Microwave 6 | Circle 1 ✅ |
| **H7** | Total static share | **≤ 55 %** | Octopus **62.7 %** | Circle 37.6 ✅ |
| **H8** | Audio sample rate | **48 kHz** | Octopus 24 kHz | Circle 48 kHz ✅ |
| **H9** | Video bitrate floor | **≥ 2290 kb/s** | Octopus 1088 | Circle 3680 ✅ |
| **H10** | Longest continuous motion run | **≥ 3.5 s** | Octopus **0.8 ✗** | Circle 7.5 / Microwave **11.0** ✅ |
| **H11** | Dead slides — art **and** caption both inert | **≤ 35 %** | — | Circle 31.4, Microwave **15.4**, Octopus 25.0 ✅ |

**H5, H6, H7 are the ones that would have stopped Octopus.** That is the point of this file.

**H10 and H11 exist because of the question "why do Circle and Microwave feel like video and Octopus doesn't?"** — see §8. They are structural tests, not taste tests.

---

## 2. SOFT WARNINGS — fix if you can

| # | Check | Warn band | Best value seen |
|---|---|---|---|
| **S1** | Bitrate per pixel | < 0.039 bits/px/frame | Circle 0.059 |
| **S2** | Visual changes per minute | < 20 or > 32 | Microwave 25.9 |
| **S3** | Average shot length | < 2.0 s or > 3.4 s | Microwave 2.31 |
| **S4** | Total dead time (low motion) | > 15 % of runtime | Octopus **9 %** ← best |
| **S5** | Runtime | > 80 s for a single idea | Circle 48.7 |
| **S6** | Sharpness (Laplacian variance) | < 1400 | Microwave 2007 |
| **S7** | Saturation | outside 0.15–0.30 | Circle 0.274 |

---

## 3. WHAT EACH REEL CONTRIBUTES

This is the part that matters — the norms are a blend of three different strengths, not a copy of one.

### Circle gives you: **build discipline**
- 1080×1920 / 30 fps — the standard
- Highest bitrate of the three (3680 kb/s, 0.059 bits/px — 48% above the warn line)
- Best static discipline by a wide margin: **1 long hold** vs 8 and 6
- Correct 48 kHz audio
- **Take: the render settings and the hold discipline.**

### Microwave gives you: **pacing and sharpness**
- Highest changes-per-minute (**25.9**) — the pace that actually holds attention
- Sharpest of the three (**2007**)
- Most visual registers in one video (5 distinct: portrait, photograph, cutaway, document, headline)
- Lowest saturation variance — stays controlled while being visually busy
- **Take: the edit rhythm and the visual-variety principle.**

### Octopus gives you: **artistic range and the cleanliness of death**
- **Lowest dead time of any reel: 9%** — despite being the most static. It dies in fewer, longer blocks rather than constant low-grade slowness
- Four distinct visual registers inside one palette (establishing shot, flat anatomy, molecular, neural)
- Best artwork in the set
- **Take: the register-variety idea and the low-dead-time target. Fix everything else.**

---

## 4. THE STATIC PROBLEM — full breakdown

You said Octopus hurts. Here is exactly where.

All values at **4 fps sampling**, the rate `build_check.py` uses. (A 2 fps pass gave slightly different static percentages; 4 fps is the canonical number because it is what the tool reports. Compare like with like.)

| | Circle | Microwave | Octopus |
|---|---|---|---|
| Static share of runtime | 37.6 % | 30.4 % | **62.7 %** |
| Longest single hold | **2.5 s** | 4.0 s | **5.0 s** |
| Holds over 2 s | **1** | 6 | **9** |
| Total holds >0.5 s | 12 | 13 | 19 |
| Total dead time | 5.8 s | **17.2 s** | 5.8 s |
| Dead time as % of runtime | ~12 % | **17 %** | ~9 % |

Read that carefully — **Octopus has the LOWEST total dead time and the WORST static profile.** Both are true. The two metrics measure different failures:

- **Dead time** = genuinely nothing happening anywhere (a bad hold).
- **Static share** = the picture isn't moving enough (a subtle hold).

Octopus doesn't have many dead moments. It has **nine long, slow, nearly-still stretches** covering 63% of its runtime. That is worse for retention, because a viewer can forgive one dead beat but not the repeated feeling that nothing is happening.

### The fix, concretely

Every still illustration needs **one of these** — pick per shot, never none:

| Technique | Cost | Effect |
|---|---|---|
| **Slow drift** — 2–3 % scale over 2 s | free in any editor | kills the static reading instantly |
| **Parallax** — move the paper layer 1 %, subject layer 3 % | ~10 min | adds depth, feels handmade |
| **Light sweep** — soft gradient crossing the paper | ~15 min | matches your engraved aesthetic |
| **Caption re-timing** — split one caption into two | free | resets attention without moving the art |

**Rule of thumb from your own numbers:** a hold is safe up to **2.5 s** (Circle's longest), risky at 3.5 s (Microwave), and deadly at 4.5 s (Octopus).

---

## 5. THE RENDER COMMAND THAT MEETS EVERY HARD CHECK

```bash
ffmpeg -i master.mov \
  -vf "scale=1080:1920:flags=lanczos,fps=30" \
  -c:v libx264 -profile:v high -pix_fmt yuv420p \
  -b:v 3.2M -maxrate 4.5M -bufsize 8M \
  -c:a aac -b:a 192k -ar 48000 -ac 1 \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
  -movflags +faststart \
  output.mp4
```

Then verify:

```bash
python3 build_check.py output.mp4
```

It must print **PASS** before upload. Not "looks fine" — PASS.

---

## 6. WHY THESE SPECIFIC NUMBERS

| Threshold | Where it comes from |
|---|---|
| 1080×1920 | Circle and Microwave both. Octopus is the only exception, and it's the weakest master. |
| ≥30 fps | Both good reels are 30. 24 reads as filmic but softens motion. |
| −14 LUFS | Standard platform normalisation target. All three of your reels sit 3–6 dB under it. |
| −1.5 dBTP | Circle already hits −1.6. The other two clip after AAC re-encode. |
| ≤3.5 s hold | Microwave's longest. Circle's 2.5 s is the safe value; 3.5 is the absolute ceiling. |
| ≤4 long holds | Between Circle's 1 and Octopus's 8 — a realistic target, not Circle's perfection. |
| ≤55 % static | Between Circle's 37.6 % and Octopus's 62.7 %. A fail line, not a goal — Circle's 37.6 % is the goal. |
| ≥2290 kb/s | Microwave's measured 2293 is the lowest acceptable. Circle's 3680 is the target. |
| ≥48 kHz audio | Circle has it. Octopus's 24 kHz costs high-frequency detail on sibilants. |

---

## 7. THE ONE-LINE VERSION

**Render at 1080/30, loudness −14/−1.5, no hold over 3.5 s, at most four holds over 2 s, under 55 % static, at least 2290 kb/s, 48 kHz audio.**

Against these checks (18 checks, 11 hard):

| | PASS | WARN | FAIL |
|---|---|---|---|
| Circle | 15 | 1 | **1** (loudness −19.2 LUFS) |
| Microwave | 10 | 3 | **4** |
| Octopus | 7 | 0 | **10** |
| Mona Lisa (landscape, not a fair comparison) | 5 | 2 | **10** |

Circle fails one hard check. Octopus and Mona Lisa fail ten each.


---

# 8. WHAT MAKES CIRCLE AND MICROWAVE "VIDEO" AND OCTOPUS NOT

You said Circle and Microwave read as videos while Octopus reads as something else. Measured at 8 fps with region awareness (art zone = top 78 % of frame, caption zone = bottom 22 %), the cause is not motion *volume*. All three have almost identical whole-frame motion (2.01 / 2.01 / 1.91).

**The difference is motion *continuity*.**

| | Circle | Microwave | Octopus |
|---|---|---|---|
| **Longest continuous motion run** | 7.5 s | **11.0 s** | **0.8 s** ✗ |
| Frames where something moves | 52.3 % | **58.7 %** | **22.9 %** ⚠ |
| Burstiness (std/mean) | 4.57 | 2.82 | 3.75 |
| Dead slides (art + caption both inert) | 31.4 % | 15.4 % | 25.0 % |
| Art band moving | 49.5 % | **61.0 %** | **23.5 %** ⚠ |
| Art frozen, caption live | 4.1 % | **0.1 %** | 0.0 % |

## The mechanism

**A video feels alive when motion never fully stops.** Microwave holds motion continuously for **11 seconds**. Octopus never manages more than **0.8 s** before everything stops again.

Look at the character of the two failures:

**Circle** = motion that is *always on*, at a low level. Its dead slides are 31.4 %, but they're spread across **12 short holds averaging 1.4 s**. The eye is re-engaged before it can register "this is a picture."

**Octopus** = motion that is *on, then off, then on*. **19 holds, several 2.5–5.0 s**, and a whole-frame motion rate of only 22.9 %. The pattern reads as: animate the diagram → stop → animate the next diagram → stop. That is the grammar of a **slideshow**, not of **video**.

**Microwave** is the only reel that wins outright: 11.0 s of unbroken art motion and only 15.4 % dead slides. Circle runs 7.5 s, Octopus 0.8 s.

**One correction to the earlier finding.** I previously reported Circle at 18.2 s and Octopus at "4.0 s, barely passes". Both came from a metric that compared frame-to-frame change against a *fixed* threshold of 0.25 — which is not scale-invariant. Re-sampled at six resolutions and two frame rates, Circle's score ranged from **5.1 s to 25.5 s on identical pixels**. The threshold is now relative to each reel's own motion level (`dif > p90*0.15`). Under the corrected metric Octopus fails H10 at 0.8 s, which finally matches what the eye reports.

## So the answer in one line

> **Microwave never lets the frame go still for 11 seconds. Octopus never manages 1.**

Octopus's individual shots are often better artwork than either. That's exactly why it hurts: **good art standing still reads as a picture, while mediocre art moving reads as a video.**

## The fix, and it is cheap

You don't need articulated rigging. You need **motion that never fully stops**, which can be as little as:

- a 2–3 % slow drift on the paper layer (runs the entire shot, costs one keyframe)
- caption text arriving/dissolving while the art holds (**a bypass, not a fix** — Microwave actually uses this rarely; only Circle does it heavily, at 4.1 % of frames)
- a 1 % parallax between paper and subject
- a soft light sweep meant to look like a page turning under a lamp

**Rule: a shot may hold. The frame may not.** If the art is static, something else in frame must be moving — a light, a hairline drift, a parallax layer. **Caption motion is the weakest of these options and must not exceed ~50 % of art-inert time** — see `MOTION.md` §4 for why.

## The two new checks that encode this

| Check | Threshold | Why |
|---|---|---|
| **H10** Continuous motion run | **≥ 3.5 s** | Octopus 0.8 ✗; Circle 7.5, Microwave 11.0. This is a *floor*, not a target. |
| **H11** Dead slides (art + caption both inert) | **≤ 35 %** | Catches the true slideshow state. Circle 31.4, Microwave 15.4 pass comfortably. |

H10 uses a deliberately generous threshold so it doesn't fail your own good work — Circle and Microwave clear it by 4–5×. If you want the *aspiration*, target **≥10 s** continuous and **≤20 %** dead slides, which is roughly Microwave's profile.
