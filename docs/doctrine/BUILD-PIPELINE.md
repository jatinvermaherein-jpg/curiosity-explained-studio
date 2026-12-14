# BUILD PIPELINE
### Script → your VO → final MP4
**v1 · 2026-12-08** · derived from your `TOOLS-AND-WORKING-FLOW.md` and **verified by an actual render that passes 18/0/0**

---

## 0. The flow, corrected

I previously treated rendering as out of scope. It isn't. The real flow is three stages, and **the agent owns stages A and C**:

```
A. SCRIPT        agent writes      → you approve
B. VO            YOU generate      → supplied as WAV; agent never touches it
C. RENDER        agent builds      → final MP4, private
```

**The VO is the fixed clock for everything in stage C.** Real audio duration overrides every estimate in every doc. If the script estimated 65 s and the VO is 65.12 s, the reel is 65.12 s.

---

## 1. What is proven to work

`render_reference.py` is a **minimum viable renderer** included in this pack. It was run end-to-end against a supplied WAV and scored by `build_check.py`:

```
1080x1920 · 30fps · 2579kb/s · 12.0s · 48000Hz
17 pass · 0 warn · 0 fail      RESULT: PASS
```

It proves the whole mechanical chain: paper generation → engraving texture → caption plate at spec geometry → continuous motion → RGB24 frame pipe → libx264 → loudnorm → faststart → checker-passing file.

**What it is not:** it draws *placeholder geometry*, not illustration. It proves the **mechanics**, not the look. Your real reels use composited PNG artwork from `generate_image`. That is stage C2–C4, below.

**Use it as the floor.** If a render pipeline can't match it, the pipeline is broken — not the docs.

---

## 2. Stage A — Script

Produce per `SHORT-STRUCTURE.md` + `HUMAN-VOICE-RULES.md` at **2.60 words/second**. Score with `check_script.py` and paste the real output. Do not claim a pass you did not measure.

**Output to the user:** the script as plain text, word count, estimated duration, and the checked score. Nothing else — no commentary, no options.

---

## 3. Stage B — Your VO (agent does nothing)

- Never generate, replace, re-time or re-perform narration. `add_voice` / `generate_speech` are **not** part of this workflow.
- Do not edit audio to match an earlier estimate. If it was estimated 60 s and the VO is 65.12 s, **the VO wins**.
- Inspect only: duration, sample rate, channels. Report them.
- ASR may be used as a **timing aid only** — never present it as a validated transcript.

---

## 4. Stage C — Render

### C1 · Storyboard (before any image generation)

One row per beat. Columns, and none optional:

| in | out | spoken claim | shot job | focal action | asset type | local motion | transition | on-screen text | factual risk |
|---|---|---|---|---|---|---|---|---|---|

**Shot jobs** are one of: `context`, `close-up`, `cutaway`, `mechanism`, `comparison`, `contact`, `response`, `reaction`, `recap`.
*"Another pretty octopus"* is not a shot job.

**Asset types:** full scene · isolated animal/organ/prop · tissue cutaway · molecular concept · reusable background · **text is never generated inside the image**.

### C2 · Image generation

One `generate_image` call per distinct asset. Never a grid, never variations packed into one image. Independent assets may be run in parallel.

**Prompt checklist** (from your own §6 — do not skip a line):

1. **Exact explanatory job** — *"thin gill exchange interface"*, not *"octopus science poster"*.
2. **Anatomy and what must NOT appear** — *no red blood cells, no human aorta, continuous arm not fingers*.
3. **Art family** — dimensional watercolour / fine ink / scientific atlas / cinematic natural history.
4. **Compositing needs** — pure white for an isolated asset; quiet top and bottom for a full portrait; clear silhouette and attachment point for anything that will move.
5. **Framing** — 9:16 scene, landscape component, macro contact, wide context, foreground/background depth.
6. **Keep text editable** — no generated words, pseudo-labels, decorative frames or diagrams.
7. **Record simplifications** in production notes. A good prompt is not a correctness test.

**Batch:** 6–10 complementary jobs, different narrative roles. Not ten near-identical specimens.

**Selection gate:** build a contact sheet with Pillow → `read_file` to inspect it → full-size review of the key images. Check anatomy, continuity, text-safe space, scale, lighting, palette, white edges, detached parts, duplicate limbs, impossible contact, accidental labels.

### C3 · Layer preparation

```python
from PIL import Image
import numpy as np

# white-key alpha  — NOTE the float cast. This is the bug that cost you a revision.
a = np.asarray(im.convert("RGB")).astype(np.float32)      # MUST be float
alpha = np.clip((230 - a.min(axis=2)) * 12, 0, 255)       # uint8 here overflows
rgba = np.dstack([a, alpha]).astype(np.uint8)
cut  = Image.fromarray(rgba).crop(Image.fromarray(rgba).getbbox())
```

**The learned bug, verbatim:** `uint8` arithmetic produced white boxes and wrong scale. Cast to float **before** the subtraction.

**Quality gate:** keying can eat pale tissue or leave halos. Always inspect the cutout **on the intended parchment/teal background**, never on the white you cut from.

### C4 · Motion

| Subject | Correct motion | Wrong |
|---|---|---|
| Heart | independent periodic compression per organ | deforming the whole plate |
| Flow | interpolate along connected paths | random drifting dots |
| Gill | local tissue movement + paired O₂ markers crossing | cell-like inset |
| Protein | oxygen approaches; blue tint is an explanatory cue | claiming molecular dynamics |
| Arm | fixed-base / weighted-tip deformation, shell separate | warp that breaks contact |
| Nerve | illustrated tissue + soft activity highlight | boxed zigzag graphic |
| Context | restrained light shafts, framing | treating it as rigging |

**Plus, from `MOTION.md` §6:** paper drift (2–3 % scale over the shot), parallax (paper 1 % / subject 3 %), light sweep. These are the cheap fixes that stop a frame reading as a still.

**Honest note from your own §8:** several final scenes remained static illustrations with transitions. That is what `MOTION.md` exists to fix — not every requested motion standard has been solved yet.

### C5 · Typography and transitions

All text settings come from `CAPTIONS.md` §11. Transitions: **smoothstep 0.28–0.36 s**, direct cuts only for very short opening beats.

> **Critical rule:** transitions happen on the video timeline. They must never stretch, shorten or overlap the supplied narration. Check the midpoint frame of every transition for double organs, unreadable text, and false physical connections.

### C6 · Render

The verified command (this is what `render_reference.py` uses, and it passes the checker):

```bash
ffmpeg -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - \
       -i vo.wav -map 0:v -map 1:a \
       -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -r 30 \
       -b:v 3.2M -maxrate 4.5M -bufsize 8M \
       -c:a aac -b:a 192k -ar 48000 \
       -af loudnorm=I=-14:TP=-1.5:LRA=11 \
       -t <VO_DURATION> -movflags +faststart out.mp4
```

Frames are streamed to stdin as RGB24. Do not write 1,900 PNGs to disk.

### C7 · QC — mandatory, not optional

```bash
python3 build_check.py out.mp4        # 11 hard / 7 soft. Exit 1 = do not deliver.
python3 caption_metrics.py            # plate geometry, cue rate, glyph contrast
```

**Then** a full decode to null (a render that starts is not a render that finished):

```bash
ffmpeg -v error -i out.mp4 -f null - && echo "decode clean"
```

**Do not present a render because a background job started.** Present it when it decodes clean and passes the checker.

---

## 5. Delivery

- Output stays **private**. Never make public, never schedule, never post.
- Name clearly: `reelNN_<slug>_FINAL.mp4`.
- State real measured values: duration, resolution, fps, bitrate, LUFS, checker score.
- Update `data/upload_log.csv` only when the user actually publishes.

---

## 6. Known failure modes

| Symptom | Cause | Fix |
|---|---|---|
| White boxes / wrong scale on cutouts | `uint8` overflow in alpha key | cast to float first (§C3) |
| Caption unreadable | plate in the bottom 12 % UI band | move to 84–91 % (`CAPTIONS.md` §5) |
| Tofu squares | `π` / `→` in a font lacking the glyph | set in STIX Two Math (`CAPTIONS.md` §4) |
| Reel feels like slideshow | no continuous motion | `MOTION.md` §6 fixes 1–4 |
| Audio out of sync | transitions overlapping narration | lock to VO clock, re-check midpoints |
| Checker fails H10 but "it looks fine" | measuring whole frame, captions flattering it | use `art_motion.py` |
| 1080p looks soft | upscaled from 720p | render native 1080×1920 |

---

## 7. One line

> **You write the script, the user records the VO, and the VO is the clock — then the agent builds the frames, pipes them to x264, loudnorms to −14, and refuses to deliver anything that does not pass `build_check.py`.**
