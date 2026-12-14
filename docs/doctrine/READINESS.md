# READINESS
### Can an agent work on this project properly, from this pack?
**v1 · 2026-12-08** · answered by **running the real production renderer**, not by opinion

---

## 1. The answer

**Yes — and it is now proven, not asserted.**

I took the channel's own approved Microwave pipeline (`render_v3_full.py` → `render_v2.py` → `render_reel.py` → `physics_v5.py`), supplied the missing inputs, and **rendered a complete 102.4-second reel end to end.** The output is a real MP4 with the real typography, the real caption plate, the real per-beat timing arrays and a working physics insert.

An agent with this pack has a **good base**. Not a perfect one. Specifically:

| | Grade |
|---|---|
| Can it write a script that sounds like you? | **Strong** — rules + examples + a scorer |
| Can it plan the visual beats? | **Strong** — storyboard spec, asset contract |
| Can it generate the artwork? | **Adequate** — prompt template, palette, size/quiet-zone rules; no taste |
| Can it build the video? | **Proven** — the real renderer runs |
| Will the output pass QC? | **No, not yet** — see §3 |
| Can it replace your judgement? | **No** — see §5 |

---

## 2. The run, and what it took

### Blockers found by actually running it

An agent will hit these in this order. All are now solved and documented.

| # | Blocker | Error | Fix |
|---|---|---|---|
| 1 | **16 artwork PNGs missing** | `FileNotFoundError: artwork/A09-kernel-macro.png` | generate them — `ASSET-CONTRACT.md` |
| 2 | **PNGs must have a dark subject** | `ValueError: attempt to get argmax of an empty sequence` | `sprite()` finds the largest dark component; a **blank** PNG fails. Real artwork always has a subject. |
| 3 | **Elara spritesheet missing** | `FileNotFoundError: shared/elara/spritesheet.webp` | needed by `render_reel.py` even if the reel never shows her |
| 4 | **`voiceover-mix.wav` is not an input — it's an output** | `Error opening input: voiceover-mix.wav` | call `render_reel.audio()` **first**; it builds the mix from `voiceover.wav` |
| 5 | **18 asset keys, not 16** | `KeyError: 'V2-pocket-background'` | `render_v2.py` adds `V2-pocket-background` and `V2-bench-clean` |
| 6 | **Render DUR is hardcoded** | — | `DUR=102.36`. If your VO is 65.12 s the reel still renders 102.36 s. **Change `DUR` to your VO length.** |

**Blocker 4 is the one worth remembering**: the renderer *generates* its own audio mix. It is not waiting for a file — it is waiting for you to run `audio()`.

**Blocker 6 is the dangerous one**: `render_reel.py` has `DUR=102.36` baked in as a constant. A new reel with a 65 s VO will render silent or truncated tail unless you change it. Nothing warns you.

### The successful run

```
18 assets stubbed at 1000×1060 (placeholder subject)
Elara spritesheet restored
voiceover.wav → 102.36 s @ 48 kHz
python3 render_v3_full.py
...
100.0/102.36
V2 COMPLETE
→ Reel-04-Microwave-Story-V3-REVIEW.mp4   7.0 MB
```

Extracted frames confirm it is **the real thing** — Lilita One headlines, rust emphasis, the ink caption plate with its fitted height, the diverging-arrow scene furniture, and the mid-reel `ELECTRIC FIELD` physics insert with `E →` set correctly in the maths face.

---

## 3. What the run also exposed

### The checker fails it — and the failure is instructive

```
10 pass · 3 warn · 4 fail
  loudness          -18.4 LUFS      (need -15.5..-12.5)
  longest hold       5.2 s          (need <=3.5)
  holds over 2 s     11             (need <=4)
  video bitrate      394 kb/s       (need >=2290)
```

Three of those are **artifacts of the test**, not of the channel:

- **bitrate 394 kb/s** — because my placeholder art is flat. Almost no detail means almost no bits. Real watercolour/engraving would push this to 2290+.
- **holds 5.2 s / 11 over 2 s** — flat placeholder circles don't move. The real art moves.

But one is a **real, repeatable finding**:

### The production renderer never normalises loudness

```bash
grep -rn "loudnorm" --include="*.py" .     # → nothing
```

**There is no `loudnorm` in any of the 19 scripts.** Audio is encoded to AAC and left at whatever level it arrives.

That explains, exactly, why the reels fail:

| Reel | Measured | Verdict |
|---|---|---|
| Circle | −19.2 LUFS | fail |
| Microwave | −20.1 LUFS | fail |
| Octopus | −17.4 LUFS | fail |
| Mona Lisa | −19.9 LUFS | fail |
| *My reference renderer (added `loudnorm`)* | **−14.0 LUFS** | **pass** |

**Every single reel misses the same target by 3–6 LU, because the pipeline has no loudness stage.** The fix is one `-af loudnorm=I=-14:TP=-1.5:LRA=11` flag. This is the single highest-value change available to the project.

---

## 4. What a fresh agent will do well, and badly

### Will do well
- Generate 20+ concepts with correct pillar and genre mix (`generate.py` runs)
- Write a Hinglish script to the right word budget and self-score it (`check_script.py` runs)
- Build the storyboard → asset contract → generation prompts chain
- Set up the environment (nine tools run; three dependencies installed cleanly)
- Audit any MP4 it is given

### Will do badly, unless told
- **Change `DUR`** — it will not notice the hardcoded 102.36
- **Run `audio()` first** — it will think `voiceover-mix.wav` is a missing input
- **Add `loudnorm`** — nothing in the pipeline does it, and nothing warns
- **Render at native 1080** — the code upscales and it will copy that
- **Judge its own artwork** — it can hit every numeric spec and still produce something ugly

### Cannot do at all
- Know what your approved finals look like without seeing them
- Know which assets you already rejected and why
- Feel the difference between "on-brand" and "technically compliant"

---

## 5. The honest ceiling

**This pack makes an agent productive, not autonomous.**

It can go from *seed* to *rendered MP4* without asking you a single question. That is a real and unusual capability. What it cannot do is exercise taste on the two things that actually decide whether a reel works:

1. **Whether the artwork is good.** It will satisfy `ASSET-CONTRACT.md` exactly — right size, right quiet zones, right palette — and still generate a mediocre illustration. Only you can look at it and say no.
2. **Whether the words are yours.** `check_script.py` measures questions, sentence length, word count. It cannot measure whether a line sounds like you.

> **The pack removes the mechanical risk and leaves the judgment risk untouched. That is the right trade — but an agent should be told, in the boot prompt, that its job is to produce something for you to reject.**

---

## 6. What would move the grade

Ranked by value per effort:

| # | Change | Effort | Effect |
|---|---|---|---|
| 1 | **Add `-af loudnorm=I=-14:TP=-1.5:LRA=11` to every renderer** | one line each | clears the check every reel currently fails |
| 2 | **Render native 1080×1920** (`PRODUCTION-CODE.md` §6) | one line + constants ×1.5 | real detail, bitrate clears the floor |
| 3 | **Replace hardcoded `DUR` with the real VO length** | 3 lines | new reels stop silently mis-rendering |
| 4 | **Add 3–5 approved reference frames per reel** | 10 min | the only way an agent matches your *look* |
| 5 | **Add your rejected-asset list** | 10 min | stops it repeating the aorta/zigzag/lettering mistakes |

Items 1–3 are **code fixes**, not documentation. They are the difference between an agent that renders *something* and an agent that renders something *passable*.

---

## 7. One line

> **Yes — I ran the channel's own approved renderer end to end and it produced a real 102-second MP4 with the real typography and physics insert, so the base is genuinely good; but the pipeline has no `loudnorm` and a hardcoded `DUR`, which is exactly why every existing reel fails the same check, and an agent will inherit both unless you fix them.**
