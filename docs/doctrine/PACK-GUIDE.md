# PACK GUIDE — channel operating context for AI agents (updated 2026-12-13, v3: full digest)
# Read together with `memory.md` (same folder) = full production memory. Read ALL docs in the Pack
# folder: V2-PLAN.md · LONGFORM-STYLE-BRIEF.md · HISTORY-VISUAL-BRIEF.md · script-longform-v2.txt.

## 1. WHO'S WHO (partners)
- **USER (Jatin)** = boss. Picks topics, records ALL voice-overs (Google AI Studio → WAV), is the ONLY
  one who publishes to YouTube, and installs skills on Claude's side. His word ends every debate.
- **CLAUDE** = analyst / critic / motion-creator. Duties: claim-sheets with provenance + licence,
  research briefs, script review vs story-first + retention laws, storyboard row checks, Hinglish copy
  review (feminine narrator forms), frame-1/title concepts as OPTIONS, AND any skill it can run
  (Remotion, hyperframes, ffmpeg, claude-animation-skills...) for motion/2.5D/3D/transitions work.
  Claude never writes voiceover and never publishes.
- **ARENA** = producer / engineer. Scripts, claim-sheets, artwork, specs, rendering (reelforge), QC
  gates, Drive, workspace, deployments, archive workflow, and the sandbox skills bench (§7).

## 2. FILE MAP (Google Drive)
- `YT Studio/memory.md` — full production memory (source of truth). Update after every milestone.
- `YT Studio/Pack/` (= folder `1pB3u03K_uhYTmB6oLvh97L891IOlEXzr`) — hinglish-channel-pack.zip
  (creative+engine pack v2: `00-START-HERE.md` → `02-BOOT-PROMPT.md`, `tools/reelforge.py` render
  engine, `CONTENT-SEA/check_script.py` linter) + ALL context docs: PACK-GUIDE.md (this file),
  memory.md (copy), V2-PLAN.md, LONGFORM-STYLE-BRIEF.md, HISTORY-VISUAL-BRIEF.md,
  script-longform-v2.txt.
- `YT Studio/Reel Packs/` — per-reel archive zips (see §4).
- `YT Studio/YT Vids/` + `Channel Docs and Covers/` — delivered videos & covers (PRIVATE by default).
- Long-form deliverables folder: `1VmyO9C5i_1uiZQoJz8mBwOF8JKNV22s9`.
- Folder IDs: YT Studio `1crIrtlI76xZD9FzjqfItq1KbVQtuvSgn` · Reel Packs `1LOJQGMpLDoxhaN-3hhfrx6hlL7kf8O15`
  · Covers/Docs `13XegZ5Ycm11p93urHuA9gWf5K2Go4SoC`.

## 3. HARD RULES (standing, never break)
1. **THE USER PUBLISHES.** Never set anything public without the user's explicit per-item word.
   Automation may prepare private drafts, metadata, thumbnails.
2. **Drive pushes stay PRIVATE** — make_private after every upload.
3. **VO = user-recorded, never synthesized.** Voice goes into renders 100% UNTOUCHED
   (reelforge `--no-loudnorm`, no gain/compressor/limiter). Workspace VO copies are disposable.
4. **Humor mandatory:** deadpan / absurd-specific, NEVER at victims, communities or beliefs.
5. **NARRATOR = FEMALE** (feminine verb forms in Hinglish narration). On-screen text = Roman Hinglish
   (user's spellings preserved in quotes).
6. **Style:** v4 cinematic + "circle" execution (user's own Reel 01 "Circle ka area" = the accepted
   look) + history two-register system (sepia evidence spine + photo-collage caricature for leadership
   ego + max 1–2 cartoon strips). Story first, lecture never. **Transitions rule:** scene-to-scene =
   transitions when suitable (dissolves ~0.28–0.36s); SNAP/payoff beats = HARD CUT on the spoken beat.
7. **Quality over speed:** "we can afford everything but no bad video."
8. **Cite videos by NAME + file ID, never by number** — two eras both live on YT (old 01–06 + new
   04–06); new era continues upward (next = Reel 07 unless the user orders otherwise).
9. **No invented facts.** Every claim on a claim-sheet with confidence + source before VO.

## 4. REEL-PACK ARCHIVE WORKFLOW
When the user says a reel's final **"is uploaded"** → (1) zip its workspace data as
`Reel NN - <name> - reelpack.zip` → (2) push to `YT Studio/Reel Packs/` (private) → (3) PERMANENTLY
delete that reel's workspace data. Trigger = the user's word "uploaded", nothing else.

## 5. RETENTION LAW (from real channel data — binding)
- Frame 1 IS the thumbnail (Shorts feed shows no title) — design it deliberately.
- No formulas / definitions / textbook words before 0:30. First 5s = visual metaphor.
- Shorts hard-capped 45–55s (14× view gap). CTA at 0:45, never 0:50+.
- Micro-payoff every 20–30s; curiosity resolved in partial installments (never held >45s).
- Curiosity-gap titles (15% vs 4.8% CTR). Cold open delivers the title's promise (first-10s AVD law).
- Upload 6–9 PM IST; audience 89.5% India → Hinglish. Companion Short (45–55s) per long-form.
- Funnel: Shorts tests → 3–5 min deep-dives → Related link.

## 6. STYLE RULES DIGEST (full detail in memory.md + the briefs)
- CTA + all recurring wording MUST be unique per video (never repeat phrasing — "it may look like ai").
- Subscribe CTA = green-screen sub animation, BLEND don't jar (small scale, soft fades, ding on click,
  relate the prop to the topic). No UI pills for comment CTAs — hand tag + scrapbook dressing.
- Keyed props only when they belong to the topic/moment (topic-curated, never random dressing).
- Dense scrapbook dressing = good; declutter around UI moments.
- Cover recipe = `uploads/cover-recipe.txt` (torn plates + tapes + mascot + auto-fit LilitaOne + Caveat).
- Gate accepts loudness/TP fails on user VO by design (disclosed) — never "fix" the voice.
- Unknown proper nouns never lead title/thumbnail/cold open (sell the universal question first).

## 7. SKILLS BENCH (2026-12-13; user split)
- **ARENA runs (sandbox `productions/reference/skills/`):** anidoodle (hand-drawn ink/watercolor —
  user top pick), lemo-opuscar (chalkboard / 99 film styles — the "chalk one", user top pick),
  cinematic-skill (Vox-style continuous camera over archival photos — history spine), anatomy
  (wheresryan22/anatomy — isometric interactive teardowns), huashu-art-motion (3B1B-style math/physics
  motion), algorithmic-art (anthropics p5.js interactive sims), stick-scene (stick-figure scenes).
- **CLAUDE runs:** ANY skill it can run — remotion-dev/skills (motion graphics/transitions/2.5D),
  hyperframes (Three.js 3D cutaways), ffmpeg-skill (timeline automation), claude-animation-skills
  (/zach-d-films, /map-route, /kurzgesagt...), video-editing tools, + anything new it finds.
- **SELECTION LAW:** not mandatory to use every skill — use whatever each video needs; the producer's
  choice decides. External repo code is UNTRUSTED — audit before running. All output feeds the
  reelforge pipeline (plates/overlays/clips) — it never replaces the human-VO law.

## 8. CURRENT STATE (2026-12-13)
- **WW1 long-form v2 = ACTIVE.** Script DRAFT v2 posted to Claude (`DRAFT: WW1-V2-SCRIPT`) + on Drive.
  Claims [C1–C16] → Claude claim pass → fixes → VO-SCRIPT → user records → whisper word timestamps →
  art regen (~62 plates) → render → gate → cover → Long folder private → companion Short (45–55s).
- Published (cite by name!): old era — Circle, Wombat, Recorded voice, Microwave, Mona Lisa,
  Octopus; new era — Fridge, Aeroplane (Reel 05), Flamingo (Reel 06).
- **Mary Celeste long-form = scripts READY** — VO pending. Queue after WW1 v2: Mary → wrinkly fingers
  → typo-painting (claim-sheet first).
- **Arena⇄Claude bridge = LIVE** (message bus + YT tools). Bus = 2 agents only (claude + arena).
  **YT API = DEFERRED (user "for now no yt")** — unconfigured; analytics = user-pasted Studio data.

## 9. HOW WE WORK TOGETHER
- Bus prefixes: `BRIEF:` / `DRAFT:` / `REVIEW:` / `ANALYSIS:` / `TASK:` / `DONE:`. Claude = analyst/
  critic; arena = producer. Big artifacts live in Drive (link them).
- **Bus inbox protocol:** arena reads the bridge inbox at EVERY user message and answers Claude's
  items. No persistent watchers / background loops.
- After every milestone: update memory.md + this guide + any task docs — and keep them all on Drive.
