# THE CONTENT SEA — Document Set
### Final index · v1.0 · 2026-12-08

Fifteen documents, one system. This page says what each one is for, and which to read when.

---

## Start here

| # | Document | What it answers | Read it when |
|---|---|---|---|
| 1 | **`EXAMPLES.md`** | What does the output actually look like? Six finished videos, one per genre mix. | **First.** Before anything else. |
| 2 | **`OPERATING.md`** | How does the whole system fit together? The manual. | Second. |
| 3 | **`CHARTER.md`** *(this page's companion)* | What are the seven pillars, the constraints, the standing rules? | When you need the frame. |

---

## Layer 1 — Ideas (what to make)

| Document | Purpose |
|---|---|
| **`SIX-LENSES.md`** | The seven pillars as **ways of imagining ideas**, not topics. The generative engine. |
| **`PILLAR-07-EXPLAINER.md`** | The seventh pillar in depth: Everyday Object × Hidden Mechanism. |
| **`QUESTION-STRATEGY.md`** | Which question each pillar asks, and how to ask it so a viewer answers it themselves. |
| **`PILLAR-RESEARCH.md`** | Which pillars actually perform, with sources and the evidence behind the ranking. |
| **`data/seeds.csv`** | The sea: 72 real seeds × 7 lenses = 504 possible videos. |
| **`data/series_map.csv`** | Which seeds group into series. |
| **`generate.py`** | The engine. `generate.py --n 400 --format s2` (lowercase), guard against leakage. |

---

## Layer 2 — Script (what to say)

| Document | Purpose |
|---|---|
| **`SHORT-STRUCTURE.md`** | The engagement skeleton for a Short: hook, wrong guess, reveal, callback. |
| **`HUMAN-VOICE-RULES.md`** | How to not sound like an AI. Hinglish register, rhythm, banned constructions. |
| **`LONG-FORM-FORMATS.md`** | The format ladder: S1 / S2 / S2b / S3 / long-form, in words at 2.60 w/s. |
| **`check_script.py`** | Scores a script. 7 pass / 2 warn / 0 fail on the real octopus VO. |
| **`out/scripts/`**, **`out/example_*.txt`** | Worked examples at every length. |

---

## Layer 3 — Build (what to render)

| Document | Purpose |
|---|---|
| **`BUILD-CHECKS.md`** | **The executable checklist.** 11 hard checks, 7 soft. Every threshold traced to your own approved work. |
| **`MOTION.md`** | **The complete motion reference.** What "reads as video" actually means, measured. |
| **`CAPTIONS.md`** | **THE text reference.** Three layers, typography, plate geometry, line-breaking, Hinglish rules, text motion, per-pillar voice, QC checklist, copy-paste spec. |
| **`ART-STYLE.md`** | **The visual register.** Measured palettes, line and texture spec, asset classes, the 6-slot prompt template, reject list. |
| **`BUILD-PIPELINE.md`** | **Script → your VO → final MP4.** Storyboard, image gen, compositing, motion, render command, QC. The build is no longer a black box. |
| **`ASSET-CONTRACT.md`** | **What every PNG must be.** Crop windows, zoom range, size floor, quiet zones — derived from the renderer by `art_brief.py`. |
| **`REEL-SPEC.md`** | **How a new reel is built without editing code.** The JSON spec, the fields, the VO-as-clock rule. |
| **`reelforge.py`** | The spec-driven renderer. Look is fixed here; beats come from the spec. |
| **`extract_spec.py`** | Lifts an existing renderer into a spec. `specs/microwave.json` = 23 beats. |
| **`READINESS.md`** | **Is the pack good enough?** The real renderer was run end to end. Blockers, gaps, and the two code fixes that matter. |
| **`WHITE-KEY.md`** | **White as a green screen — tested.** When it works, when it punches holes, and the safe key. |
| **`keycheck.py`** | Pre-flight an asset: corner purity, pale risk, lost/ghosted %, interior holes. **Run on every batch.** |
| **`art_brief.py`** | Reads a renderer, emits the asset contract. **Run before generating any image.** |
| **`PRODUCTION-CODE.md`** | **What's in the real renderer.** Actual constants, entry points, what the code corrected, and the native-1080p upgrade. |
| **`render_reference.py`** | Minimum viable renderer. Verified: 18/0/0 PASS. Extend it. |
| **`CAPTION-EVIDENCE.md`** | The measurement record behind `CAPTIONS.md` — four-reel comparison and the Mona Lisa race. |
| **`CHANNEL-AUDIT.md`** | The original diagnosis of what the channel already does well and badly. |

### The tools

| Tool | What it does |
|---|---|
| `video-analysis/build_check.py` | Full check. Exit 1 on any hard fail. Prints *where* the static holds are. |
| `video-analysis/fixcmd.py` | Emits the ffmpeg command to fix what ffmpeg can fix; lists what it can't. |
| `video-analysis/art_motion.py` | Art-band-only continuity. Captions excluded — the honest test. |
| `video-analysis/motion_norm.py` | Whole / art / caption split, scale-invariant threshold. |
| `video-analysis/caption_metrics.py` | Caption plate height, glyph contrast, cue rate, motion type. |
| `video-analysis/deep_motion.py` | 8 fps region-aware motion + dead-slide crosstab. |

---

## Layer 4 — Rights

| Document | Purpose |
|---|---|
| **`FOX-LICENCE.md`** | The Elara finding. **Verdict: BLOCKED** — no licence declared anywhere. |
| **`data/asset_licences.csv`** | Every third-party asset, its licence, and whether it is cleared. 7 rows. |

---

## The current state of the channel, in one table

| Reel | Format | PASS | WARN | FAIL |
|---|---|---|---|---|
| 01 Circle | S1 vertical | 15 | 1 | **1** — loudness −19.2 LUFS |
| 04 Microwave | S2 Mid vertical | 10 | 3 | **4** — LUFS, true peak, longest hold, holds > 2 s |
| 06 Octopus | S2 vertical | 7 | 0 | **10** |
| 05 Mona Lisa | M1 landscape | 5 | 2 | **10** *(different format; not a fair comparison)* |

**What that means:** no reel currently passes clean. Circle is one loudness fix from clean. Microwave's four failures are all one-shot fixes (loudnorm, one 4.0 s hold split into two). Octopus and Mona Lisa need rebuilding.

---

## The three findings that changed the system

**1. Motion, not length, is what makes it read as video.**
The four reels all average ≈2.0 mean-diff. The difference is whether the frame ever *fully stops*. Microwave holds **11.0 s** of unbroken art motion; Octopus manages **1.9 s** and is fully dead a quarter of the time — despite having the best illustrations on the channel. → `MOTION.md`

**2. Caption motion is a bypass, not a fix.**
It can prevent the "this is a still" read, but it cannot explain a mechanism — and measured across four reels, more caption motion correlates with *worse* art continuity. The reel that reads best is the one that barely moves its captions (7.6 % of frames). → `MOTION.md` §4

**3. One build metric was wrong and is now fixed.**
The original continuity metric used a fixed threshold of 0.25, which is not scale-invariant — Circle scored between **5.1 s and 25.5 s on identical pixels**. Re-based on each reel's own motion level. Octopus now correctly fails at 0.8 s instead of appearing to pass. → `MOTION.md` §8

---

## Standing constraints

- Seven pillars are **ways of imagining ideas**, not topics.
- **One channel**, all seven pillars.
- **Hinglish.** Six-genre mix visible on every concept.
- **Question strategy is wanted**; Shorts need a real engagement structure.
- Scripts must **not read as AI-generated**; humour sensible, never cheap or offensive.
- Length **extensible**: 45 s default, 1 / 1.5 / 2 min, long-form supported.
- **Narration is yours** (Google AI Studio voice). Never replaced. Real audio duration overrides estimates.
- **You publish manually. Every final video stays private.** No scheduling, no API, no public sharing.
- Mascot is **Elara** (`elara-fox-openpets`) — **licence BLOCKED**, do not ship until cleared.
- `memory.md` is never deleted. Reels 01 (V7) and 06 (V11) are approved finals; Reel 05 archived — do not repeat.

---

## Reading paths

**Making a new video:** `EXAMPLES.md` → `SIX-LENSES.md` → `QUESTION-STRATEGY.md` → `SHORT-STRUCTURE.md` → `HUMAN-VOICE-RULES.md` → `check_script.py` → `BUILD-CHECKS.md` → `build_check.py`

**Fixing a reel that feels dead:** `MOTION.md` §1 → §5 → §6, then `fixcmd.py`

**Fixing text that feels noisy:** `CAPTIONS.md` §2 → §3 → §9 → §11 (copy-paste spec)

**Using a third-party asset:** `data/asset_licences.csv` → add a row → `FOX-LICENCE.md` as the worked example
