# CAPTIONS
### The complete text reference for this channel
**v2 · 2026-12-08** · corrected against the **render source code**, which is authoritative

> **This is the single place text-on-screen is defined.** It supersedes and absorbs `CAPTION-SYSTEM.md`. Where it disagrees with an older doc, this one wins — the conflict log is in §12.

---

## 1. What a caption is for

A caption is not a transcript. It is **the one sentence the viewer must not miss**, placed so they cannot miss it.

Your own style doc says it exactly: *"Captions are paraphrases, not a certified verbatim transcript."* That single line settles most design questions:

- It does **not** have to match every spoken word.
- It **must** match the spoken meaning at that moment.
- It **must never imply** word-level accuracy it doesn't have.
- It can **drop** filler — "umm", "yeah", "toh" — that the voice needs and the eye doesn't.

**Test:** mute the reel. If the captions alone tell the story, they're doing their job. If they're a wall of half-sentences that only make sense with audio, they're subtitles pretending to be captions.

---

## 2. The three layers — do not collapse them

This is the most common failure on the channel, and it's why some frames feel busy. There are **three different things** that all look like "text", and they have opposite rules.

| Layer | What it is | Moves? | Position | Max |
|---|---|---|---|---|
| **A. Caption plate** | The spoken beat, paraphrased | **Never drifts** — fixed plate | Lower region, identical every shot | 2 lines |
| **B. Frame headline** | The *shot's* claim — editorial, often a question | Can animate in (plate-slide) | Upper region | 1 line, occasionally 2 |
| **C. Editorial furniture** | Footnotes, labels, arrows, disclosures, mascot tags | Static | Small, low-contrast, edge-anchored | 1 short line |

**The rule:** layer A is for the ear-follows-eye channel. Layer B is for the eye-only channel. Layer C is for credibility. **A frame may carry A+B, or A+C, but never A+B+C at full volume.**

Circle breaks this constantly — it runs A, B, C and a fourth decorative text element (red washi-tape boxes) simultaneously, which is why its measured cue rate is **140 per minute**.

---

## 3. What the four reels actually do

Plate located per frame from extracted stills, not inferred.

| | Circle | **Microwave** | Octopus | Mona Lisa |
|---|---|---|---|---|
| Plate style | **coloured paper tabs, no dark band** | dark rounded plate | dark plate, wide | mixed: dark text over art, quote cards, sometimes none |
| Plate height | n/a (no band) | **6.9 %** of frame | 12.0 % | 20.6 % |
| Plate present | 6 % of frames *(tabs, not a band)* | **100 %** | 100 % | 82 % |
| Glyph contrast | 134 | **209** | 198 | 188 |
| **Cue rate (changes/min)** | **140.3** | **18.8** | 45.1 | 47.1 |
| Caption changes (% frames) | 56.8 % | **7.6 %** | 18.8 % | 19.7 % |
| Text lives in | 4 competing levels + decoration | 2 levels | 2–3 levels + arrows | 1–2 levels, inconsistent |

**Microwave is the reference.** It changes its caption about once every 3.2 seconds — exactly its average shot length. Circle changes eight times as often.

---

## 4. Typography

### The stack you commissioned

From `memory.md`, these are the six fonts and their **assigned jobs**. The critical instruction that came with them was: *"Intentional hierarchy; do not switch fonts randomly per word."*

| Font | Job | Use for |
|---|---|---|
| **Lilita One** | chunky rounded retro headlines | frame headlines (layer B), cover text |
| **Lobster Two Bold Italic** | flowing connected vintage accent | an accent *phrase*, sparingly — never a whole caption |
| **Bree Serif** | editorial display + selected captions | captions where you want warmth |
| **Manrope Bold** | readable supporting text | **default caption font** (layer A), labels |
| **Caveat** | short handwritten annotations | layer C annotations only |
| **STIX Two Math** | math symbols, superscripts | formulas — **π, →, ×²** must live here |

### The glyph trap — already bitten once

`memory.md` records it directly: **Caveat lacks `→` and `π`**; DM Serif Italic lacked some math symbols. Result: tofu squares.

**Rule: any frame containing π, →, ×, ², fractions or subscripts is set in STIX Two Math.** Before any render, grep the text for `[π→×²³½¼°±≤≥]` and confirm the chosen font has the glyph. One tofu square in a maths video costs more credibility than a whole weak shot.

### Sizes

Measured from your Reel 06 implementation (`CHANNEL-STYLE-AND-WORKFLOW.md` §33), scaled to the 1080×1920 target:

| Element | At 720×1280 (as built) | **At 1080×1920 (target)** |
|---|---|---|
| Primary heading | ~37 px | **~55 px** |
| Serif line | ~34 px | ~51 px |
| **Caption line** | 22–24 px | **33–36 px** |
| Supporting label | 15–21 px | 22–31 px |

These are **implementation values, not accessibility thresholds** — your own doc flags that. The real test is: *view at arm's length on a phone, in daylight.* If you have to squint, it's too small, whatever the number says.

### Hierarchy

**Two levels, ratio roughly 3 : 1 in cap height.** Not a measured law, but the pattern Microwave uses without exception and it scans cleanly:

```
LEVEL 1  — the beat.    Large, heavy, 1 line.        "Aur phir… POP!"
LEVEL 2  — the qualifier. Much smaller, 1–2 lines.    "Aur kuch hi der mein… POP! POP! POPCORNI!"
```

Level 2 is **noticeably** smaller. If a viewer can't tell at a glance which line to read first, the hierarchy has failed.

### Case

- **Sentence case** for captions and headlines. `Haath apni alag sarkaar nahi chala rahe.`
- **ALL CAPS** only for labels and furniture: `NOTICE / QUESTION / TEST`, `ELECTRIC FIELD`, `HEMOCYANIN`, `IRON`.
- **Never** all-caps a whole caption — it reads as shouting and kills the editorial voice.

---

## 5. Layout

### The plate

```
┌──────────────────────────────┐  ← 0 %  (top)
│                              │
│         [ frame art ]        │
│                              │
│──────────────────────────────│  ← 78 %  art band ends
│  ┌────────────────────────┐  │  ← 84 %
│  │  caption line 1        │  │     plate: 7 % of height
│  │  caption line 2        │  │
│  └────────────────────────┘  │  ← 91 %
│                              │  ← platform UI zone
└──────────────────────────────┘  ← 100 %
```

| Property | **Real value (code)** | At 1080×1920 |
|---|---|---|
| Plate top | **1080 / 1280 = 84.4 %** | 1620 px |
| Plate height, 1 line | **66 px = 5.2 %** | 99 px |
| Plate height, 2 lines | **104 px = 8.1 %** | 156 px |
| Horizontal inset | **40 px = 5.6 %** | 60 px |
| Corner radius | 14 px = 1.1 % of height | 21 px |

| Wrap width | **600 px = 83 % of frame** | 900 px |
| Line height | **38 px (1.31 × text size)** | 57 px |
| Text colour on plate | `#FFF1D8` | |
| Plate fill | `#2B2626` (INK `#302B26`) | |

**Correction.** I previously listed a fixed **7 %** plate. That was a *bounding box* I measured across frames, not the plate itself. The real code **fits the plate to its text**:

```python
y=1080; h=len(ls)*38+28
ImageDraw.Draw(im).rounded_rectangle((40,y,680,y+h),14,fill=INK)
```

One line → **5.2 %**; two lines → **8.1 %**. That is better design than a fixed band: there is never dead space inside the plate. Build to this, not to 7 %.

**Safe area.** Treat **top 10 % and bottom 12 %** as untouchable. The platform overlays its own UI there (handle, caption expander, action rail). Nothing important — no proof detail, no number, no label — may sit in those bands. Your style doc already says *"do not cover proof details"*; this is the mechanical version of that rule.

**Crop check.** Landscape assets (Mona Lisa) must be checked in the upload preview before posting — the style doc flags this explicitly. A 16:9 frame is not a vertical edit.

### Line rules

| Rule | Value |
|---|---|
| Max lines in a caption | **2** (your standing rule) |
| Max characters, line 1 | 34 |
| Max characters, line 2 | 52 |
| Max characters on screen at once | **~85** |
| Reading speed budget | ≤ 17 characters/second of caption time |

### Where to break a line

Break at a **grammatical boundary**, and break so that **line 2 carries the new information.**

```
✅  Haath apni alag sarkaar
    nahi chala rahe.                 ← subject line / predicate line

✅  Oxygen le jaane waale protein mein
    iron hota hai.                   ← setup / payoff

❌  Haath apni alag
    sarkaar nahi chala rahe.         ← breaks mid-phrase
```

**Never break between a postposition and its object** (`mein` / `se` / `ko` / `par` must stay with what follows or precedes, consistently). In Hinglish this is the single most common ugly break.

---

## 6. Hinglish caption writing rules

Your style doc: *"Captions: compact Roman Hinglish, normally max two lines, safe lower region. Match meaning and audio."*

**Do:**
- **Roman script only.** No Devanagari mixed in — it changes the font metrics and looks like a rendering error next to Roman text.
- **Write the way it's spoken**, not the way it's transliterated. `nahi chala rahe` ✓ · `nahīn calā rahe` ✗
- **Keep English technical nouns in English** — *protein, oxygen, iron, copper, nerve, brain*. Translating them makes it sound like a textbook, and they're shorter on screen.
- **Cut fillers.** `Aur kuch hi der mein… POP!` not `Aur phir kuch hi der ke baad aisa hua ki… POP!`
- **Match the voice's tense and certainty.** If the VO says *"shayad"*, the caption says *"shayad"* — never *"zaroor"*. This is a factual-integrity rule, not a style one.

**Don't:**
- Don't caption a claim the VO doesn't make.
- Don't put a number in a caption that the frame doesn't also show.
- Don't use a caption to add a joke the script doesn't have — the reveal must land in the audio, the caption only echoes it.
- Don't translate an idiom literally. `pocket gaya kaam se` was a *good* caption; it would be ruined as `the pocket went from work`.

---

## 7. Text motion

There is a **live conflict** in your own materials on this, and it needs resolving in one place. See §12. This section is the resolution.

### Approved

| Motion | Use | Duration |
|---|---|---|
| **Plate slide** (band arrives/leaves as an object) | **default for all captions** | 0.28–0.36 s smoothstep, 8–12 px |
| Whole-line lift / fade | headline entrances | 0.30–0.40 s |
| Short stagger (2–3 words) | one emphatic word per reel, max | 0.06 s offset per word |
| Stamp settle | verdict / reveal cards | 0.20 s, 1 overshoot, no bounce |
| Underline sweep | tying a headline to an object | 0.35 s |
| Paper-label slide | furniture / labels | 0.30 s |
| Masked reveal | rare, for a revealed document | as needed |

### Banned

- **Recurring left-to-right crop wipe / typewriter on headlines or captions.** (Your explicit objection: *"why always typewriter effect on text?"*)
- **Glyph-level animation on captions** — no per-letter pop, no letter-by-letter typing.
- **Bouncing, elastic or wobbling text.**
- **Text that drifts or repositions during a shot.** The plate stays put.

### The measured reason glyph animation is banned

| | Circle (glyph-animated) | Microwave (plate-slide) |
|---|---|---|
| Caption motion type | **95.1 % glyph-level** | **96.8 % plate-slide** |
| Cue rate | **140.3 / min** | **18.8 / min** |
| Longest unbroken art motion | 3.9 s | **11.0 s** |

Circle's animated text fires **eight times** as often, and its art carries *less* continuity. Animated letters don't buy legibility — they buy the *feeling* of activity, which is exactly the thing `MOTION.md` §4 identifies as a bypass.

### The variety principle

Your style doc's resolution: *"Typewriter is allowed selectively, not on every phrase… resolve to VARIETY with purpose. Keep captions stable and readable; avoid bouncing text. Hold complete phrases."*

**Operational version:** **captions use one motion — plate-slide — and never vary.** The variety budget is spent on **headlines and reveals**, where a mid-reel change is notice, not noise. A viewer should never have to re-learn how to read your captions.

**Also from the style doc, worth repeating:** *"short .76 s opening beats are a reading-time risk, not a pacing benchmark."* Do not open with a caption that's only on screen for 0.76 s.

---

## 8. Captions per pillar — one setting each

Same system, different register. The plate geometry never changes; the **headline** voice and the **furniture** change.

| Pillar | Series | Headline voice | Caption register | Signature furniture |
|---|---|---|---|---|
| **L1** What happened? | Raaz Jo Reh Gaya | question, restrained | past tense, documentary | `RECORD`, date/place, source slug |
| **L2** Why did they believe? | Jab Dimaag Ne Maan Liya | the belief, quoted flatly | present tense, psychological | `THEY BELIEVED`, never `THE TRUTH` |
| **L3** What if reality differed? | Agar Sach Kuch Aur Hota | second person, intimate | present tense, immersive | **`FICTION` in the first 2 s — mandatory** |
| **L4** Impossible past | Ateet Jo Nahi Hua | counterfactual, seductive | real-half: documentary; invented-half: labelled | **split label: `RECORD` / `INVENTED`** |
| **L5** Who was responsible? | Bhoola Hua Case File | case-file question | past tense, evidentiary | `EVIDENCE`, `CONTRADICTION`, `OUTCOME` |
| **L6** What can science establish? | Vigyan Se Jaanchta Hai | method question | precise, hedged | `METHOD`, `RESULT`, `LIMIT` — **STIX Two Math for any figure** |
| **L7** Object × mechanism | (explainer) | the mechanism question | present tense, causal | `NOT TO SCALE`, `CONCEPTUAL`, `SIMPLIFIED` |

**Two pillar-specific rules that are non-negotiable:**

1. **L3** — the fiction flag goes on screen **in the first 2 seconds**, in the furniture layer, at legible size. Not a caption, not a whisper.
2. **L4** — the label is *"not optional"* per `SIX-LENSES.md`; this is the lens most likely to damage credibility. Every invented element gets a furniture label.

**The disclosure line** (from Reel 05, and it's good): *"Visuals include AI-assisted illustrated reconstructions… Reconstructions are not original footage."* Keep this pattern. It belongs in furniture, not captions.

---

## 9. Defects found in the live reels

These are real, read off extracted frames at full resolution.

### (a) Unit notation inconsistent — Octopus

Three frames in the same reel:
- `Haath apni alag sarkaar nahi chala rahe.` — plate typeface, no unit label
- `Do dil hain.` — caption **+ "Unit: Gill"** in a different, smaller face
- `Mr. DNA.` — small abbreviation

The same reel alternately labels human comparisons and doesn't. **Fix:** pick one. Either every human-comparison caption carries a unit tag, or none does.

### (b) A factual error that contradicts the channel's own rule — Octopus

On-screen caption in the blue-blood shot: **"Hemocyanin ye kaam karta hai. Ismein copper hota hai."** — *"It has copper in it."*

`MOTION.md`'s preserved production rules and your own correction list both state: **haemocyanin is a protein; the copper is the atom bound inside it, not the molecule.** The on-screen text flattens that into "has copper in it," which is the exact error the channel already corrected once in the VO.

**Fix:** `Hemocyanin ye kaam karta hai. Iske andar copper atom hota hai.`

### (c) A caption that places the octopus in the wrong phylum — Octopus

Caption reads **"Terra dil oxygen waala khoon ko bakki body tak leke jata hai."** — while the VO and the channel's fact sheet treat octopus as a **mollusc** (not a "terra"/terrestrial animal; and note the double-z spelling of *bakki*).

**Fix:** `Teen dil oxygen wala khoon poori body tak le jaate hain.` (plural — three hearts). Verify against the approved VO wording before changing; if the VO says it, the VO is the problem and should be flagged separately.

### (d) Proof detail sitting in the platform UI zone — Circle

A caption (**"se laga do"**) sits at roughly **99 % of frame height** — inside the bottom 12 % overlay band. On Instagram this is partly covered by the caption expander and the action rail.

**Fix:** all text lifted to the 84–91 % band.

### (e) Four competing text levels — Circle

One frame carries: headline (`Ek upar. ek neeche.`), body (`Ek slice upar… agla neeche.`), label (`FLIP`), annotation (`AADHI BOUNDARY`), plus a pointing-hand graphic. Nothing tells the eye where to start.

**Fix:** demote the decorative red tabs to **icon-only** (no text), keep two levels.

### (f) Inconsistent plate — Mona Lisa

Some frames use a dark caption bar, some a semi-transparent quote card, some no text at all (82 % plate presence). The reel never establishes a reading rhythm.

**Fix:** one plate spec for the whole piece.

**Estimated effect of (e)+(f) alone:** Circle's cue rate should fall from 140 to roughly 25/min, and Mona Lisa gains a stable reading position — without touching a single illustration.

---

## 10. QC checklist

Run before every render.

- [ ] **Three layers, not four.** Count text elements in the busiest frame. If > 3, cut.
- [ ] **Two levels per caption**, ratio ~3 : 1 in cap height.
- [ ] **≤ 2 lines**, ≤ 85 characters on screen.
- [ ] **No break** between postposition and its object.
- [ ] **Plate at 84–91 %**, fixed, identical every shot.
- [ ] **Nothing in the top 10 % or bottom 12 %.**
- [ ] **Glyph check:** any `π → × ²` set in STIX Two Math. No tofu.
- [ ] **Sentence case** on captions; ALL CAPS only on labels.
- [ ] **Cue rate 15–25 / min.** Above 35 = rework.
- [ ] **Zero glyph animation.** Plate-slide only.
- [ ] **Hinglish is Roman**, technical nouns in English, fillers cut.
- [ ] **Certainty matches the VO** — no `zaroor` where the VO said `shayad`.
- [ ] **Fiction label present in first 2 s** (L3) / **invented elements labelled** (L4).
- [ ] **Mute test:** captions alone still tell the story.
- [ ] **Phone test:** legible at arm's length, in daylight.

### Measure it

```bash
# plate height, glyph contrast, cue rate, motion type
python3 /home/user/video-analysis/caption_metrics.py
```

---

## 11. Copy-paste spec

```yaml
LAYERS
  A caption   : plate, fixed, 84-91% height, max 2 lines
  B headline  : upper region, max 1 line, Lilita One or Bree Serif
  C furniture : edge-anchored, small, low contrast, static
  rule        : A+B or A+C. Never A+B+C at full volume.

PLATE
  top          84.4% of frame height (1620 px @1920)
  height       FITS TEXT: 66px per line + 28px pad @720
               -> 1 line 5.2%  |  2 lines 8.1%   (@1080: 99px / 156px)
  bottom margin 10.6% (~203 px @1920)
  inset        5.6% horizontal (60 px @1920)
  wrap width   83% of frame (900 px @1920)
  line height  1.31 x text size
  fill         INK #302B26
  text         #FFF1D8
  radius       1.1% of height (21 px @1920)
  position     FIXED - identical every shot

TYPE
  caption (A)  : Manrope Bold / Bree Serif, 33-36 px @1920, sentence case
  headline (B) : Lilita One / Bree Serif,      ~55 px @1920
  label (C)    : Manrope Bold, ALL CAPS,      22-31 px @1920
  math         : STIX Two Math ONLY (pi, arrow, superscripts)
  accent       : Lobster Two Bold Italic - one short phrase, sparingly
  handwriting  : Caveat - annotations only; NO arrow, NO pi glyph

WRITING (Hinglish)
  script        roman only
  technical     keep in English (protein, oxygen, copper, nerve)
  fillers       cut
  certainty     must match VO exactly
  length        <= 85 chars on screen, <= 17 chars/second

MOTION
  captions      plate-slide in/out, 0.28-0.36 s smoothstep, 8-12 px
  letters       NEVER animate
  headlines     one of: line-lift / stamp-settle / underline-sweep
  captions      never vary motion within a reel
  cue rate      15-25 changes per minute

SAFE AREA
  top 10%       untouchable
  bottom 12%    untouchable
  crop check    landscape assets verified in upload preview
```

---

## 12. Conflict log

Two places where your materials disagree. Resolutions are mine and are stated so you can overrule them.

**1. Typewriter / animated typography.**
- `memory.md` records your explicit objection: *"why always typewriter effect on text?"* and the standing rule *"No recurring left-to-right crop wipe/typewriter for headlines or captions."*
- `CHANNEL-STYLE-AND-WORKFLOW.md` §34 records a later request: *"New explicit request animated typography (typewriter and other types)."* It resolves to *"VARIETY with purpose."*

**Resolution:** **captions never animate at glyph level (§7).** Typewriter stays available for *headlines and reveals*, used once or twice per reel, never recurring. This honours both instructions — the objection was to *recurrence*, and the later request asks for *variety*, which a fixed caption motion plus varied headlines delivers.

**2. Caption style variety.**
- `memory.md` lists several caption treatments as legitimate: *"cream strip with dark text/red underline; red tab with cream chunky font; editorial serif ink with light keyline."*
- The measured finding is that **one consistent plate reads best** (Microwave), and that multiple treatments co-existing is what makes Circle's text noisy.

**Resolution:** the *variety* in `memory.md` is real and was a considered direction — but four treatments **within one reel** is what produces 140 cues/min. **Assign one treatment per pillar (or per series)** and hold it. Variety across the channel; consistency within a reel.

---

## 13. One line

> **A caption is the one sentence the viewer must not miss: a plate that fits its text at 84.4 % down a 720×1280 frame, two type levels, two lines maximum, Roman Hinglish that paraphrases rather than transcribes, arriving on a plate-slide and never animating its letters — while the headline above it does the varying, 15–25 times a minute, and never inside the 10 % / 12 % bands the platform covers.**
