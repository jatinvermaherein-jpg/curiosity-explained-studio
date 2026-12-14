# WORKFLOWS — how work moves through the studio

## 1. PRODUCTION WORKFLOW v2 (binding for every video — kickoff §3 preserved)
The standing process, unchanged from the approved channel practice:
1. **Topic selection** — user picks from Creative Development proposals (pillars/lenses, curiosity-gap titles).
2. **Research & claim-sheet** — every claim sourced + confidence + licence BEFORE any VO. (`docs/doctrine/` research law.)
3. **Scriptwriting** — story-first Hinglish script (BORE structure: question → open loop → slow reveal → payoff at end; humour law). Lint (`production/engine/check_script.py`). **Frozen version** recorded.
4. **VO recording** — **the User records all narration** (external process). Never synthesized/re-recorded/re-mastered.
5. **VO breakdown** — transcribe + word-level timings (proven pattern in `registry/tools.md`), align to frozen script, VO identity verification.
6. **Open discussion** (user + specialists): (a) image-gen plan (tool/plates/licences) (b) skills/engines plan per beat family.
7. **Visual language agreement** — palette, camera grammar, transitions, type. Disagreements → user with options.
8. **FULL visual description in text** — every beat described BEFORE any generation. Binding document ("generate nothing that contradicts this").
9. **Work division** — tasks split with owners on `WIP-STATE.md`.
10. **Asset creation** — Asset Foundry pipeline (generate → key → register), QC'd on sight.
11. **Animation build** — approved components only (release gates!); specs + deterministic renders.
12. **Audio & assembly** — VO mixed 100% untouched (standing loudness waiver); foley/music at whisper level; grade recipe (sat+vignette+unsharp+grain ONLY).
13. **QC gate** — `build_check.py` (11 hard / 7 soft) + visual QC per beat + animation QA (Stage 7 extensions) + VO-untouched proof.
14. **Cover & delivery** — cover recipe; frame-1=thumbnail law; Drive archive private; MANIFEST + zip.
15. **User approval → publishing** (manual, by user only).

## 2. ANIMATION LAB RELEASE PROCESS (governance §5)
**Experimental → Benchmarked → Validated → Production Approved.**
- Experimental: built for a demo/experiment; documented limitations; lab-only.
- Benchmarked: numbers recorded in `BENCHMARK-ARCHIVE/` (render time, peak RAM system+process, prep cost, reusability).
- Validated: independent review + regression test + deterministic double-render check.
- Production Approved: user approval in `DECISIONS.md`; pinned in `registry/engines.md`; enters stable production.
Versioned components; regression tests mandatory from Validated onward.

## 3. CHECKPOINT PRODUCTION PROCEDURE (governance §9 — user-initiated videos during development)
Suspend safely → commit → update CURRENT_STATE/WIP-STATE/MASTER-ROADMAP → checkpoint handoff → identify stable production release → produce with approved capabilities → archive → record new issues → return to the exact recorded development checkpoint. Eleven steps, mandatory, in governance §9.

## 4. MEMORY-UPDATE PROCEDURE (after every substantial step)
1. Update the task line in `WIP-STATE.md` (date · step · outputs/IDs · next · blockers).
2. If the step changed status: `CURRENT_STATE.md`; if it changed plans: `MASTER-ROADMAP.md`; if it changed anything: `CHANGELOG.md`.
3. Substantial session ends: `SESSION-LOG.md` entry (template inside) + `HANDOFFS/` entry.
4. Measurements → `BENCHMARK-ARCHIVE/`; failures/pitfalls → `FAILURE-ARCHIVE/`; lab work → `ANIMATION-LAB-STATE.md`; production events → `PRODUCTION-STATE.md`.
5. Keep `MEMORY.md` compact — update pointers only.

## 5. HANDOFF PROCEDURE (end of every substantial session)
Create `HANDOFFS/YYYY-MM-DD-SESSION-NNN-title.md` containing: what was done (files changed) · what is verified/measured · what is unfinished · exact next actions · blockers/authorizations needed · where the durable records were updated. A fresh agent must be able to resume from the handoff + `WIP-STATE.md` alone.

## 6. REVIEW ROUTINES (specialist collaboration)
- M1 reviews motion/animation work (choreography, physics believability, motion law). M2 independently reviews technical claims, runs benchmarks, proposes alternatives. Both post `REVIEW:` messages on the bus and record verdicts in the relevant record.
- Reviews cite evidence (stills, measurements, spec lines). Owner of the task decides; conflicts escalate to the User.
