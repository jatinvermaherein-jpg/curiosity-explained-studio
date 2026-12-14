# CAN AN AGENT BUILD A VIDEO FROM THIS ZIP?
### An honest capability assessment · 2026-12-08

**Short answer: yes — end to end. Script, then your VO, then a final MP4.**

*(Corrected 2026-12-08: the first version of this page called rendering a blocker. That was wrong — the agent renders, and the mechanics are now proven by a real render that passes 18/0/0. See `BUILD-PIPELINE.md`.)*

This page exists so you pack the ZIP knowing exactly what a fresh agent can and cannot do with it. It is not a sales pitch for the docs.

---

## 1. What is actually in the pack

| | count |
|---|---|
| Documents | **27** |
| Data files | 11 CSVs/markdown |
| Generation tools | 2 (`generate.py`, `check_script.py`) |
| Analysis tools | 10 (`build_check.py`, `fixcmd.py`, `caption_metrics.py`, `motion_norm.py`, …) |
| Renderer | 1 (`reelforge.py`) |
| Production scripts | 11 (reference pipeline, `knowledge/`) |
| Python files total | **32** |
| Fonts | **9 typefaces** (9 TTF + 8 OFL licence texts) |
| Mascot | Elara fox spritesheet (`tools/elara/`) |
| Working starter reel | `start-here/` — 3 beats, 9.00 s, plus `demo-vo.wav` |

---

## 2. What a fresh agent can do well

| Capability | Confidence | Why |
|---|---|---|
| Generate idea concepts from seeds × lenses | **High** | `generate.py`, `seeds.csv`, `SIX-LENSES.md` are self-contained and mechanical |
| Pick the right pillar and question | **High** | `QUESTION-STRATEGY.md` is explicit per lens |
| Write a Hinglish script that doesn't sound like AI | **High** | `HUMAN-VOICE-RULES.md` + `EXAMPLES.md` + `check_script.py` gives it a target *and* a scorer |
| Structure a Short correctly | **High** | `SHORT-STRUCTURE.md` + `LONG-FORM-FORMATS.md` give word budgets at 2.60 w/s |
| Score its own script and iterate | **High** | `check_script.py` runs offline, no dependencies |
| Audit a finished render | **High** | `build_check.py` etc. run on any MP4 |

**The script pipeline is genuinely closed.** An agent given this pack can go seed → concept → script → self-score → revise, without asking you anything, and the output should be usable.

---

## 3. What a fresh agent cannot do

| Gap | Severity | Detail |
|---|---|---|
| **Match your exact look** | High | Render *mechanics* are solved and proven (`render_reference.py` → 18/0/0 PASS). What is not included is your composited artwork library and your production scripts, so a fresh agent builds the right *structure* with its own art. |
| **Reuse your existing art** | High | Artwork is generated fresh per reel via `generate_image`. The 40 PNGs in your inventory are not in the pack. |
| **Install the fonts** | Medium | Six fonts named with assigned jobs, but no `.ttf` files ship. A fresh agent fetches them from Google Fonts, or falls back to DejaVu as `render_reference.py` does. |
| **Verify facts** | High | `evidence_anchor` names a starting archive per seed, but the agent must do its own research. **The docs cannot make it correct — only honest about what's unverified.** |
| **Judge whether it looks good** | High | It can score a render on 18 checks. It cannot say whether the fox looks charming. |
| **Match your voice exactly** | Medium | `HUMAN-VOICE-RULES.md` gets close. Only `EXAMPLES.md` + the real VO samples anchor the register, and those are transcripts, not audio. |
| **Know what's already published** | Medium | `upload_log.csv` and `series_map.csv` exist but an agent may ignore them unless told to read them first. |

---

## 4. The honest verdict by deliverable

| You ask for | Can it deliver? | Quality |
|---|---|---|
| 20 video concepts with genre mix | **Yes** | Good |
| A full script, Hinglish, 65 s | **Yes** | Good — and self-scored |
| A shot-by-shot storyboard with caption text | **Yes** | Good — `CAPTIONS.md` §11 is a spec |
| A cover / thumbnail brief | **Yes** | Adequate |
| **An actual MP4** | **Yes** | Proven — renderer passes 18/0/0 |
| **Artwork for the MP4** | **Yes**, but its own art | no reuse of your library |
| A QC report on an MP4 you supply | **Yes** | Good |

> **So: it can produce the script, and then the finished MP4 once you supply the VO. The one thing it will not match is your exact composited artwork, unless you add the asset library and your production scripts.**

---

## 5. What shipped, against the original wishlist

The earlier version of this page listed five things "to add if you want a video-capable ZIP". All five were added. Status:

| # | Originally listed as missing | Status in this pack |
|---|---|---|
| 1 | The production scripts | **Included** — 11 scripts in `knowledge/reference-pipeline/`, untouched |
| 2 | The font folder with OFL licences | **Included** — 9 TTF + 8 OFL licence texts in `tools/fonts/` |
| 2b | A renderer that reproduces the look | **Included** — `tools/reelforge.py`, spec-driven |
| 3 | Reference frames to show the idiom | **Partly** — 3 transparent plates in `start-here/`; no 3–5 JPEG stills per reel |
| 4 | A VO sample with text + duration | **Included** — `start-here/demo-vo.wav` (9.00 s) |
| 5 | `memory.md` — accumulated decisions | **Not included** — it stays private on Drive |

Items 1, 2 and 2b are what turned "can describe a video" into "can build one". The two genuine gaps left are **reference stills** (item 3) and **`memory.md`** (item 5) — neither blocks a render.

---

## 6. What NOT to include

- **The MP4s.** ~100 MB, unreadable by a text agent, and they make the ZIP slow to attach. Ship frames instead.
- **`MOTION-FINDINGS.md`** — it is the narrative of how a finding was reached, including a correction. `MOTION.md` is the reference. Keep it only if you want the agent to understand *why*, not *what*.
- **`CHANNEL-AUDIT.md`** — superseded by `DOCS-INDEX.md` §"current state" and `BUILD-CHECKS.md`.
- **`CAPTION-EVIDENCE.md`** — the measurement record. Useful if the agent must defend a number; noise if it just needs the spec.

---

## 7. Load order that actually works

An agent told "read all 27 docs" will skim. Give it an order and a stopping condition.

| Order | File(s) | Why here | Stop when |
|---|---|---|---|
| 1 | `DOCS-INDEX.md` | the map | agent can name the 4 layers |
| 2 | `OPERATING.md` + `SIX-LENSES.md` | the model | agent can explain seed × lens |
| 3 | `AGENT-PROTOCOL.md` | the rules of operation | agent knows what it may invent |
| 4 | `EXAMPLES.md` | **the target** | agent has read at least 3 of 6 examples fully |
| 5 | `HUMAN-VOICE-RULES.md` + `check_script.py` | write + score | `check_script.py` returns 0 fails |
| 6 | `SHORT-STRUCTURE.md` + `LONG-FORM-FORMATS.md` | shape + length | word budget stated |
| 7 | `CAPTIONS.md` | text spec | can produce the §11 YAML unprompted |
| 8 | `BUILD-CHECKS.md` + `MOTION.md` | build spec | can list the 11 hard checks |
| 9 | `data/seeds.csv` + `generate.py` | the sea | concepts generated |
| 10 | `PILLAR-RESEARCH.md`, `PILLAR-07-EXPLAINER.md`, `QUESTION-STRATEGY.md`, `FOX-LICENCE.md`, `CAPTION-EVIDENCE.md`, `MOTION-FINDINGS.md` | reference | read on demand only |

**Rule: files 1–9 are mandatory and in that order. File 10 is a reference shelf — the agent dips into it, it does not read it front-to-back.**

---

## 8. The measurable answer

| Question | Answer |
|---|---|
| How many docs? | **27** + 11 data files + 11 tools (+ `reelforge.py`) |
| Can a fresh agent make a *script*? | **Yes — high confidence** |
| Can it make a *storyboard*? | **Yes** |
| Can it make an *MP4*? | **Yes — `reelforge.py`, 9 fonts, Elara sprite, working demo** |
| Can it *audit* an MP4? | **Yes** |
| Is the ZIP worth sending? | **Yes — as a complete writing, production and QC system.** |
| What makes it production-capable? | Already is: `reelforge.py` + fonts + Elara + `start-here/` demo (§5) |
