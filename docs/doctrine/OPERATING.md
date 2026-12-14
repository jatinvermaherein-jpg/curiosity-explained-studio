# THE CONTENT SEA — Operating Manual

**What this is:** not a list of 60 video ideas. A **system for generating an unlimited number of them**, built from your six lenses plus a pool of real historical material.

**Read in this order:**
0. **`DOCS-INDEX.md`** — the full document set, what each one is for, and reading paths
1. `EXAMPLES.md` — **read this first**: six finished videos, one per genre mix
2. `SIX-LENSES.md` — what your six pillars actually are now
3. `QUESTION-STRATEGY.md` then `SHORT-STRUCTURE.md` then `HUMAN-VOICE-RULES.md` — the craft layer
4. `data/seeds.csv` — the sea (72 seeds, growing)
5. `AGENT-PROTOCOL.md` — how an agent operates it without breaking credibility
6. `generate.py` — the engine

**Building a video:** `BUILD-PIPELINE.md` (script -> your VO -> MP4) · `BUILD-CHECKS.md` (checklist) · `MOTION.md` · `CAPTIONS.md`

---

## The mental model

```
        SEEDS  (44 real things)          ×       LENSES  (your 6 questions)
   ┌──────────────────────────┐            ┌──────────────────────────────┐
   │ G01  Roanoke             │            │ L1  What happened?           │
   │ G13  Antikythera         │            │ L2  Why did they believe it? │
   │ I01  Indus script        │   ───►     │ L3  What if reality...?      │
   │ I17  Bhawal Sarkar       │            │ L4  What if impossible...?   │
   │ ... 40 more              │            │ L5  Who was responsible?     │
   └──────────────────────────┘            │ L6  What can science prove?  │
                                           └──────────────────────────────┘
                        ↓
              44 × 6 = 264 possible videos
```

Add one seed → you gain six concepts. Add one lens → you gain 44. **The sea compounds; a list does not.**

Two reservoirs, kept deliberately balanced:
- **Global** (22) — your baseline.
- **South Asia** (22) — your moat. Indian primary-source mysteries in Hinglish are far less covered than "world's unsolved mysteries," and the evidence is genuinely good: ASI excavation reports, colonial court records, epigraphy, published aDNA.

---

## Quick start

```bash
cd content-sea
python3 generate.py --n 40                     # a fresh pool
python3 generate.py --lens 6 --sort fit        # easiest credibility-builders first
python3 generate.py --region south_asia        # the moat
python3 generate.py --exclude-used             # skip what you've already made
```

Outputs land in `out/concept_pool.csv` and `out/concept_pool.md`.

---

## The one workflow to remember

```
SEED → LENS → CLAIM SHEET → QUESTION STACK → BEAT SHEET → SCRIPT → HUMAN PASS → check_script.py → QC
              ↑                                                      ↑
      (nothing gets written before this)              (separate edit, never merged)
```

Two load-bearing walls:
- **The claim sheet** stops the channel becoming the thing it's meant to be an antidote to.
- **The question stack** stops the video becoming a list of facts with a title on top.

```bash
python3 check_script.py my_script.txt --format s2   # mechanical voice/rhythm gate
```

Validated per format: `--format s1|s2|s3|m1|m2` (word ranges differ — see `LONG-FORM-FORMATS.md`).

---

## Launch recommendation

Do **not** launch six series at once. Six series across 18 videos means none of them register as a series — that's a straight contradiction of your own Strategy 7.

**Phase 1 (weeks 1–3, 12 videos):** two series that share research infrastructure.
- **Lens 1 — Raaz Jo Reh Gaya** (historical investigation)
- **Lens 6 — Vigyan Se Jaanchta Hai** (science investigates)

Both draw from the same archive work, both are facts-only, both build credibility. Lens 6 in particular does something almost nobody in this niche does: shows *how* we know.

**Phase 2 (weeks 4–6):** add **Lens 2** and **Lens 5**. Both are investigative, both use the claim sheet without change.

**Phase 3 (weeks 7+):** add **Lens 3** and **Lens 4** — the fiction lenses — once you have an audience that trusts you enough to follow you into invention. These are the highest-risk lenses (AI-video saturation, low trust, easiest to accidentally present fiction as fact) and they should come last, not first.

Hinglish content travels on WhatsApp and family-group sharing. Lens 1 and Lens 5 travel best there. Lens 3 does not.

---

## Rights posture (missing from the original playbook — decide before production)

| Asset type | Position |
|---|---|
| Pre-1900 photographs, documents, newspaper pages | Public domain in most jurisdictions. Verify per item. |
| Museum object photography | Usually **not** free — institution holds the photo rights even when the object is ancient. Use official open-access collections where offered, or link rather than embed. |
| Still-in-copyright artwork/archival film | Do not build the video around it. |
| Government archaeological reports (ASI etc.) | Often usable with attribution; check the specific publication. |
| AI-generated visuals | Yours, but **must be labelled** `Illustrative reconstruction` — never presented as an archive photo. |
| Maps and diagrams | Make them yourself. |

Practical rule: **if a video only works because of one spectacular copyrighted image, that video is fragile.** Build from materials you can show legally, or commission/generate your own reconstruction.

---

## Voice and language rules (Hinglish)

- Hindi syntax carrying English technical nouns. The register is *spoken*, not literary.
- Technical terms stay in English: *radiocarbon dating*, *spectral evidence*, *sonar*, *X-ray CT*. Do not translate them into Sanskritised Hindi — nobody says those words out loud.
- Dates and numbers in digits, read naturally: `1590`, `2000 saal`.
- **Banned openers:** "Kya aap jaante hain…", "Namaskar doston…", "Aaj hum baat karenge…". These waste the only three seconds you have.
- **Banned words unless literally true:** *rahasya* (when the answer is known), *aliens*, *shraap*, *impossible*, *scientists hairan hain*.
- Write for the ear, then read it aloud once. If you stumble, the viewer will too.

---

## What to add next, in priority order

1. **More South Asian seeds.** Target 60 SA seeds. This is the moat — every one you add is six concepts nobody else is making in Hinglish.
2. **Grow `hooks.csv` as you write.** Any hook that performed well gets saved back into the bank so it defines the voice.
3. **A `visuals.csv` per-seed.** Which specific archival object/diagram/scan goes on screen for each lens. This is where production speed actually comes from.
4. **A `used_ideas.txt` discipline.** Track every `SEED-LENS` pair published, so the 60-day duplication rule is enforceable rather than aspirational.

---

## Files

```
content-sea/
├── OPERATING.md                  ← this file
├── SIX-LENSES.md                 ← the six transformations, with series names and hooks
├── EXAMPLES.md                   ← six complete worked examples, one per genre mix
├── QUESTION-STRATEGY.md          ← the five-question stack, question bank, per-pillar shapes
├── SHORT-STRUCTURE.md            ← the 7-beat map, captions, sound, loop, failure diagnosis
├── HUMAN-VOICE-RULES.md          ← AI tells, rhythm, conversational markers, humour system
├── LONG-FORM-FORMATS.md          ← the format ladder: 45s → 90s → 2min → 10min → 25min
├── PILLAR-07-EXPLAINER.md        ← pillar 07: your channel's native mode + wrong-guess structure
├── CHANNEL-AUDIT.md              ← what your Drive archive says vs what the playbook assumes
├── PILLAR-RESEARCH.md            ← which pillar actually performs, with sources
├── BUILD-CHECKS.md               ← 11 hard build checks measured from your own reels
├── MOTION-FINDINGS.md            ← why Circle/Microwave read as video and Octopus doesn't
├── ASSET-CONTRACT.md             ← every PNG the renderer needs + crop/zoom contract; use art_brief.py
├── WHITE-KEY.md                  ← white-as-green-screen: tested, with the safe key + keycheck.py
├── ART-STYLE.md                  ← the look: real palette, line/texture, asset classes, prompt template
├── BUILD-PIPELINE.md             ← script -> your VO -> final MP4, with the verified render command
├── PRODUCTION-CODE.md            ← the real renderer: actual constants, entry points, corrections
├── render_reference.py           ← minimum viable renderer, verified 18/0/0
├── CAPTIONS.md                   ← THE text reference: plate, type, Hinglish, motion, per pillar
├── CAPTION-EVIDENCE.md           ← the measurement record behind CAPTIONS.md
├── MOTION.md                     ← the complete motion reference (supersedes MOTION-FINDINGS)
├── DOCS-INDEX.md                 ← the document set, what each is for, reading paths
├── FOX-LICENCE.md                ← OpenPets/Elara licence position
├── data/series_map.csv           ← 7 named series, seeds assigned
├── data/upload_log.csv           ← tag every upload by pillar or the experiment is unreadable
├── data/asset_licences.csv       ← every third-party asset needs a row before monetisation
├── check_script.py               ← mechanical validator: run on every script
├── AGENT-PROTOCOL.md             ← intake, status rules, claim sheet, script, QC, refusal
├── generate.py                   ← seed × lens concept generator
├── data/
│   ├── seeds.csv                 ← the sea: 44 seeds with evidence anchors
│   ├── hooks.csv                 ← per-seed Hinglish hook + story line
│   ├── claim_sheet_template.csv  ← fill before writing any script
│   └── metrics_preregister.csv   ← thresholds set BEFORE publishing
└── out/
    ├── concept_pool.csv          ← generated, sortable
    └── concept_pool.md           ← generated, readable
```
