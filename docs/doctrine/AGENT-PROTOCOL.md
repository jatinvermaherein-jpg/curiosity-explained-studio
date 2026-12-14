# AGENT PROTOCOL
### How an AI agent operates this content sea

This file is written so you can paste it into any agent session as operating instructions. It is deliberately mechanical: **no step requires taste, judgement or vibes.**

---

## 0. The invariant

> Every seed is real material. Every lens is a question. **The lens decides what may be invented — never the seed.**

If an agent ever invents a historical detail to make a story work, the run has failed, regardless of how good the output reads.

---

## 1. INTAKE — how a new seed enters the sea

A seed is a row in `data/seeds.csv`. It must fill every field:

| Field | Rule |
|---|---|
| `seed` | The thing itself, named plainly. Not a question, not a title. |
| `region` | Global or South Asia (keeps the reservoir balanced). |
| `era` | Date or range. Approximate is fine, `c.` prefix allowed. |
| `domain` | One of the controlled values: lost_settlement, lost_expedition, undeciphered_text, ancient_site, ancient_tech, hoax_forgery, identity_fraud, mass_belief, media_manipulation, prejudice_miscarriage, crime_unsolved, crime_solved, theft, epidemic_disease, ancient_dna, palaeoclimate, material_science, earth_science, marine_archaeology, geography, astronomy, scientific_method, scientific_anomaly, climate_collapse. |
| `status` | **The honesty field.** One of: `DOCUMENTED`, `DISPUTED`, `LEGEND`, `CONTESTED`. See §2. |
| `evidence_anchor` | The specific place an agent should start research. Named institution, journal or archive preferred. **Never write "various sources."** |
| `core_mystery` | One sentence, the actual tension. No adjectives doing the work of facts. |
| `visual_hook` | One image someone could actually put on screen. |
| `fiction_ready` | yes/no — can a Lens 3/4 story be built on it without breaking its own logic. |
| `tags` | Pipe-separated. |

Then add the seed's Hinglish lines to `data/hooks.csv` (`hook_hinglish`, `story_line_hinglish`). These are the voice — write them as spoken Hindi-English, not translated English.

**Intake test — reject the seed if:**
- the mystery only exists because nobody has read the source material;
- the "mystery" is a debunked claim being kept alive;
- the only evidence is other YouTube videos;
- the seed is a *topic* ("ancient aliens", "lost civilizations") rather than a specific thing.

---

## 2. STATUS — the four-value honesty scale

This is the most important field in the whole system. It controls what the channel is allowed to say.

| Status | Means | Lens 1 allowed? | Lens 5 allowed? | Lens 2 allowed? | Lens 6 allowed? | Lens 3/4 |
|---|---|---|---|---|---|---|
| `DOCUMENTED` | Established events, contested details only | ✅ | ✅ | ✅ | ✅ | ✅ |
| `DISPUTED` | Competing scholarly interpretations | ✅ present all sides | ✅ | ✅ | ✅ | ✅ |
| `LEGEND` | Cultural story with no evidential base | ❌ **never** | ❌ **never** | ✅ *as belief* | ❌ | ✅ clearly framed |
| `CONTESTED` | Politically or ideologically charged | ✅ carefully | ✅ carefully | ✅ | ✅ | ✅ |

**Hard rule:** a `LEGEND` seed can only enter the channel through Lens 2 (studying why people believe it) or Lens 3/4 (declared fiction). The generator already enforces this — do not bypass it.

---

## 3. GENERATION — producing concepts

```
python3 generate.py --n 40                  # mixed pool
python3 generate.py --region south_asia     # SA reservoir only
python3 generate.py --lens 6 --sort fit     # easiest science videos first
python3 generate.py --exclude-used          # skip what's in out/used_ideas.txt
```

When a concept is picked for production, append `SEED-LENS` to `out/used_ideas.txt` (e.g. `G01-L1`).

**Scoring the generated pool — agent must re-rank before proposing anything:**

| Criterion | Question | Weight |
|---|---|---|
| Evidence floor met | Does a Tier-A source exist that I can name right now? | gate — fail = reject |
| Opening strength | Does the visual hook work in under 1 second, muted? | 3 |
| Specificity | Is there one object, date, name or number a viewer can hold onto? | 3 |
| Payoff exists | Does the evidence actually *arrive* somewhere? | 3 |
| Freshness | Has this been covered to death in Hinglish? | 2 |
| Effort | `difficulty_1_8` ≤ 5 preferred for launch phase | 1 |

Reject a concept scoring under 18/24 even if it sounds exciting. Exciting-but-unprovable is exactly what this channel exists to not be.

---

## 4. CLAIM SHEET — mandatory before any script

Every factual video gets this table filled **before a single line of narration is written.** One row per claim.

```csv
claim,category,source,source_tier,confidence,on_screen_treatment
"John White returned in 1590",documented_fact,"NPS historical account; White's 1590 narrative",A,high,"state as fact"
"Colonists assimilated into local tribes",supported_interpretation,"scholarly consensus, multiple historians",B,medium,"attribute: 'most historians argue...'"
"What happened to the 115 colonists",disputed_or_unknown,"no conclusive evidence",-,unknown,"say plainly that it is unresolved"
"CROATOAN meant a specific place",disputed,"competing readings",B,low,"do not assert one reading"
```

**Categories are the only permitted vocabulary:** `documented_fact`, `supported_interpretation`, `disputed_or_unknown`, `speculation`, `fiction`.

**Agent self-check after filling the sheet:** count the rows. If `documented_fact` is 0 or 1, the video cannot be Lens 1 or 6 — downgrade it to Lens 2 or 3, or kill it.

---

## 4b. QUESTION STACK — mandatory before scripting

Before writing a word, the agent outputs the five questions in this exact form. If any of Q1–Q4 cannot be filled, the concept is not ready.

```
Q1 HOOK        (0:00)  |  <question>  |  shape: number / identity / contradiction / decision / cause
Q2 INVESTIGATE (0:11)  |  <question>  |  wrong answer a viewer would guess: <...>
Q3 SECOND      (0:20)  |  <question>  |  job: raise cost / move timeframe / shift suspect / change scale
Q4 PAYOFF      (0:36)  |  <question>  |  answers Q1 how: <...>
Q5 CLOSE       (0:43)  |  <question>  |  genuinely open because: <...>
```

Hard checks:
- Q1 has an object, a number or a name.
- Q2 has an obvious *wrong* answer available.
- Q3 makes Q1 more urgent, not merely adds information.
- Q4's wording answers Q1's wording.
- Q5 is unresolved *in the record*, not withheld for effect.
- Exactly **one** question stays open. Not two.

See `QUESTION-STRATEGY.md` for the full bank and the per-pillar question shapes.

---

## 4c. BEAT SHEET — before the script, not after

The agent fills the seven beats from `SHORT-STRUCTURE.md` with a one-line intent each. The word budget is a hard constraint:

| Beat | Time | Words |
|---|---|---|
| 1 Hook | 0:00–0:03 | 8–12 |
| 2 Context | 0:03–0:11 | 18–24 |
| 3 Clue | 0:11–0:20 | 20–28 |
| 4 Second question | 0:20–0:28 | 18–24 |
| 5 Turn | 0:28–0:36 | 20–28 |
| 6 Payoff | 0:36–0:41 | 16–22 |
| 7 Close + loop | 0:41–0:45 | 8–14 |

An agent must not write prose until all seven beats exist as intents. Total must land in **108–152 words**.

---

## 5. SCRIPT — Hinglish, 45 seconds

### Voice rules
- **Hinglish, spoken register.** Hindi syntax carrying English technical nouns. Not Hindi translation of English sentences, not English with "yaar" sprinkled in.
- Second person for investigation: *"dekho", "socho", "dhyan do"* — this is Golden Strategy 5, making the viewer an investigator.
- Numbers and dates in digits: `1590`, `2000 saal`, `129`.
- No filler openers. Banned: *"Kya aap jaante hain", "Namaskar doston", "Aaj hum baat karenge"*.
- Banned words unless literally true: *rahasya* (when the answer is known), *aliens*, *shraap*, *impossible*, *scientists hairan*.

### Structure (45s ≈ 110–130 Hinglish words — Hinglish is denser than English)
```
0–3s    HOOK        The contradiction or the object. No setup.
3–12s   CONTEXT     When, where, what. Two facts only.
12–30s  INVESTIGATION  The evidence, one clue at a time, in the order a person would find them.
30–40s  PAYOFF      What the evidence actually establishes.
40–45s  CLOSE       One honest line: what remains unknown, or the correction.
```

### Human voice pass — mandatory, separate edit
After the script is factually clean, run the nine-step Human Humanity Pass in `HUMAN-VOICE-RULES.md` §8. Do not fact-check and de-robotise in the same pass — they fight each other.

Minimum bar before QC:
- sentence length swings between ≤5 and ≥20 words;
- 1–2 conversational markers (*to*, *hi*, *bas*, *yaani*, *ab*);
- **2 jokes maximum**, placed by the beat chart, targets checked against the safe/never table;
- zero items from the seven AI tells;
- cut 15% of the words.

### On-screen source card
Every factual video carries, for the whole duration, a small persistent line in the lower third:
> `Source: <institution/journal>, <year>`

This is not optional. It is the difference between "trust me" and "check me." On Shorts the description is nearly invisible — the evidence has to be *in the frame*.

### Fiction labelling (Lens 3/4)
- Lens 3: `[KALPANIK]` / `[FICTION]` in the first 2 seconds, on screen, plus spoken once.
- Lens 4: the real half carries the source card; the invented half carries `[KALPANIK HISSA]` from the moment it starts.

---

## 6. QC — the gate before publish

Agent runs this checklist and outputs PASS/FAIL per line. Any FAIL stops the video.

1. Every factual claim appears on the claim sheet.
2. Every `disputed_or_unknown` claim is spoken as unresolved, not as a reveal.
3. `LEGEND` seed did not enter through Lens 1, 5 or 6.
4. No invented quotation in quotation marks.
5. No causal claim built on correlation alone (especially Lens 2 and 6).
6. Source card present and correct.
7. Fiction labelled, if any.
8. Payoff actually answers the hook's question.
9. Victims described without graphic detail; no perpetrator glorification.
10. Pronunciations checked (names, place names, non-English terms).
11. Safe zone respected: no critical text within the outer margins of a 9:16 frame.
12. Title text readable at thumbnail size, muted.
13. Five-question stack filled; exactly one question left open.
14. Word count in 108–152; sentence lengths swing ≤5 to ≥20.
15. Two jokes maximum, placed by the beat chart; **no joke targets a victim, a belief, or a named suspect**.
16. Pillar 5 humour check: crime videos carry 0–1 line, aimed only at institutional failure.
17. Last frame equals first frame (loop closed).
18. 15% word cut applied

---

## 7. REFUSAL PROTOCOL

An agent must **stop and report** rather than improvise when:

- the only available source is another content creator;
- the story requires a claim that contradicts the scholarly consensus without saying so;
- a Lens 4 fiction cannot be separated cleanly from the real record in the same 45 seconds — split it into two videos instead;
- a seed is politically charged and the evidence genuinely does not settle it — state that, don't pick a side for engagement;
- rights for the key visual are unclear (see OPERATING.md §Rights).

Reporting format: `BLOCKED — <seed> / <lens> / <reason> / <what would unblock it>`.
