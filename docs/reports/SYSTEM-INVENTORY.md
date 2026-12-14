# SYSTEM-INVENTORY — Curiosity Explained · full workspace/workflow/tools audit
**Compiled 2026-12-14** (read-pass over every workspace doc: MEMORY.md · WIP-STATE · PACK-GUIDE · CONTENT-SEA doctrine set · handovers · briefs · skill repos · manifests). Authoritative snapshot for the "big step ahead" planning.

---

## 1. PARTNERS & ROLES
| Who | Role |
|---|---|
| **USER (Jatin)** | Boss. Topics · ALL voice-overs (Google AI Studio → WAV, never synthesized) · the ONLY publisher · installs skills · final word on every debate. Wants honest pushback. |
| **CLAUDE** | Motion/animation craft = PRIMARY MISSION (studio-grade 2.5D/3D/camera realism). Secondary: analyst/critic — claim-sheets with provenance, script review vs retention, storyboard checks, Hinglish copy review. Cannot render or record. Never publishes. |
| **ARENA** | Producer/engineer (this lane). Scripts, claim research, artwork, specs, renders, QC gates, Drive, archive, skills bench, deployments. "Thinks at length and is slow; acceptable." |

Channel: **Curiosity Explained** · handle Curiosity.explained.visually · Hinglish visual explainers (science, nature, maths, perception, history) · 89.5% India audience · NARRATOR = FEMALE (feminine verb forms) · on-screen text = Roman Hinglish (user's spellings preserved).

## 2. SKILLS INVENTORY

### Arena bench (`productions/reference/skills/`) — arena runs these
| Skill | What it actually is (read from the repos) |
|---|---|
| **anidoodle** | Hand-drawn ink/watercolour FILM ENGINE — **FULL engine v0.10.2 present locally** at `skills/anidoodle/engine/` (audited at source 2026-12-14): canvas-core w/ **mechanismKit.ts** (real 3D mechanism parts, explode/fold), style adapters (incl. adaptScrapbook), determinism gates, procedural SFX; deps esbuild/three/playwright-core, **node_modules NOT installed**. The `directory/` copy = craft guides only (32 style recipes, `machines.md` workflow). **User top pick.** |
| **lemo-opuscar** | LemoLab film-style library (101 folders / 99 styles; each = STYLE.md + a code-made demo film) + full pipeline code (`core/render` headless-Chrome frames→ffmpeg, `core/audio` music/foley synth, `core/three`). Director/technique workflow docs. **MY-STYLES system: fork a library style and keep it as your own, or author a new style from a blank page** — the style-change engine. **User top pick ("chalk one").** |
| **cinematic-skill** | "cinematic-film" — narrated documentaries drawn entirely in code: one continuous camera + motion blur + handheld drift, prints/clippings/typeset docs/stamps/maps/routes, 7 looks, licence-aware Wikimedia fetcher, map builder, synth SFX, captions/SRT, memory-aware parallel render. **Engine = Skia-Python (documentary board world); `skia-python` NOT installed locally** (provisioning pending). History spine. |
| **huashu-art-motion** | Large art-motion engine v1.3.2 (Chinese-origin): 35–55 art style recipes (Dunmur, Ghibli, watercolour, pixel…), brush.js/render.js/post.js libraries, **9 explainer grammars** (t1_3b1b/t3_finance/y1_kurzgesagt/y2_vox/y3_whiteboard/y4_storytime/y5_kinetic…), parametric clip engine (playwright, JSON specs), medium-layer painting, storyboard_lint + film_gate + deliver.py red-light QA. |
| **anatomy** | wheresryan22/anatomy — **mechanism-figure engine** (MIT): isometric SVG machines of 40–240+ solids w/ springs, sliders, hinges, rolling-coin physics, dial gauges; lathe+tube geometry kits; per-frame depth re-sort; geometry/line AUDIT tooling; WebGL FX layers; 8 examples (raptor-engine, arcade-cabinet…). Frame-renderable via headless Chrome. **Core asset for mechanical scenes.** (audited 2026-12-14) |
| **algorithmic-art** | ⚠️ **README only — the skill implementation is ABSENT from the workspace** (audited 2026-12-14; would need explicit re-fetch + audit). |
| **stick-scene** | Canvas stick-figure explainer widgets (idle/action loops) + **contact-sheet frame renderer + motion-glitch detector** (jump/arm-through-face/squash/pop taxonomy — adopt into QC). Character focus = out of scope per direction. |

### Claude-side skills (from the handover; Claude reports what's actually loaded)
channel-claim-sheet · channel-motion-spec · channel-style (yt-channel pack) · hyperframes (16 motion skills: Three.js 3D cutaways) · ffmpeg-skill · claude-animation-skills (/zach-d-films, /map-route, /kurzgesagt…) · Remotion (via `npx remotion skills add` or the proven `npx --package=skills@1.7.0 -- skills add remotion-dev/skills` workaround — 14 skills).
**SELECTION LAW:** use what each video needs — the producer's choice decides. External repo code = UNTRUSTED, audit before running. **Policy-block:** changelog-video skill (synthetic Annie VO breaks the VO law).

## 3. WORKSPACE MAP (what lives where)
| Path | Contents |
|---|---|
| `MEMORY.md` (128 KB) | Permanent production memory §0–§23 + digests. NEVER delete. |
| `WIP-STATE.md` | Live task board (Drive twin `1YDUAVliGofoHiBaMvyjkfqFmRUOySEKv`). |
| `memory-drive-sync.md` | Drive-sync copy helper ([NO-DRIVE] lines stripped). |
| `productions/reference/` | PACK-GUIDE · CLAUDE-HANDOVER-COMBINED (+PROMPT) · LONGFORM-STYLE-BRIEF · HISTORY-VISUAL-BRIEF · YT-STUDIO-AI-PROMPT · circle-kit · shared-kit (fonts, sub-anim.mp4, 23-file P-prop kit) · skills bench (7) · mcp-bridge. |
| `productions/wrinkly-fingers/` | Reel 08 canon: gen-spec.py v4.3 · build-spec.json · pipeline.sh v4.2-grade · script.txt v2.2 FROZEN · vo.wav + vo-words.json · sprite-bake/cardify/blend-kit · **VISUAL-DESCRIPTION.md v1.0 (BINDING)** · claim-sheet · MANIFEST · QC jpgs. |
| `productions/airplane-remotion-kit/` | T3 Remotion kit (render-verified): motion-spec 19 beats · vo-words 173 words · 3 plates + 56 drop-in sprites + draw-prims.py · spec-tool.mjs · Remotion src. |
| `productions/ww1-start/` | WW1 long-form text kit: script-longform-v2.txt v2.4 · claim-sheet-longform-v2.csv (24 claims) · V2-PLAN · BEAT-SKELETON · vo-verify. |
| `productions/compute-manager/` | STRUCTURE.md v1 (fleet design, pending user confirm). |
| `productions/IDEAS.md` | Idea bank. |
| `hinglish-channel-pack-v2/` | Engine pack: reelforge 7.4 + **CONTENT-SEA doctrine set (§5)** + tools/build_check.py + video-analysis suite + fonts + CONTENT-SEA data (seeds.csv 72 seeds × 7 lenses = 504 concepts). |
| `tmpl/fridge/fridge-heat/` | The Fridge template (script + MANIFEST) — the reusable build pattern. |
| `google_drive/` | Connector creds (NEVER-DELETE) + transient upload staging. |
| `uploads/` | User uploads (`fixed-plugins/` protected). |
| `.bridge-endpoint` / `.bridge-secret` / mcp-bridge | Arena⇄Claude message bus (2 agents only: claude + arena). |
| `.acct-protocol.md` | **ops-protocol file (workspace-only)** — never referenced in Claude-facing docs. |
| `.pydeps` → `.cache/pydeps-keep` | python deps + ffmpeg binary (`bin/ffmpeg` symlink — NEVER bulk-delete). |

## 4. DOCTRINE LIBRARY (the laws, and where each lives)
| Layer | Documents |
|---|---|
| **Production memory** | MEMORY.md (§0–§23) + PACK-GUIDE (101-line operating digest) |
| **Handover/protocols** | CLAUDE-HANDOVER-COMBINED.md — session-limit ("bulk at once"), project-scope (switchable projects), effort/thinking calibration, model policy (Sonnet 5.5 = workhorse, Haiku = clerical, judgment = arena+user; FREE-plan fuel tactics) |
| **CONTENT-SEA (15-doc system)** | Layer 1 IDEAS: SIX-LENSES (7 pillars as ways of imagining) · PILLAR-07-EXPLAINER · QUESTION-STRATEGY · PILLAR-RESEARCH · seeds/series data · generate.py. Layer 2 SCRIPT: SHORT-STRUCTURE · HUMAN-VOICE-RULES · LONG-FORM-FORMATS · check_script.py. Layer 3 BUILD: BUILD-CHECKS (11 hard/7 soft) · MOTION.md (motion laws, measured) · CAPTIONS.md (text law) · **ART-STYLE.md (the visual register)** · BUILD-PIPELINE · ASSET-CONTRACT · REEL-SPEC · reelforge.py · WHITE-KEY · PRODUCTION-CODE · READINESS · CAPTION-EVIDENCE · CHANNEL-AUDIT. Layer 4 RIGHTS: FOX-LICENCE + asset_licences.csv |
| **Per-video binding** | VISUAL-DESCRIPTION.md (Reel 08 v1.0 = "generate NOTHING that contradicts this") |
| **Format briefs** | LONGFORM-STYLE-BRIEF (Curiosity Loop, safety-ladder, LEMMiNO discipline) · HISTORY-VISUAL-BRIEF (two-register history system) |
| **Retention law** | PACK-GUIDE §5 + handover §4 (frame-1 = thumbnail · 45–55s hard · formula ≥0:30 · CTA ~0:45 · micro-payoff 20–30s · curiosity-gap titles · 6–9 PM IST) |

## 5. WORKFLOW SYSTEM
**Production workflow v2 (binding, §8 of the handover):** 1) Script agreed → user records VO → breakdown (transcribe + word timings). 2) **OPEN DISCUSSION** (user + arena + claude): image-gen plan + skills-use plan per beat family. 3) Arena & Claude **mutually agree** visual language (disagreements → user with options). 4) **FULL VISUAL DESCRIPTION as text before generating anything** → user reviews. 5) Divide work → generate → build.
**Standing ops laws:** VO user-recorded & 100% untouched (no loudnorm/gain/limiter/join-resample on VO — single AAC encode at mux only) · VO identity = transcribe+match before use (swap law) · claim-sheet before VO (no invented facts) · user publishes only · Drive uploads private · cite videos by NAME+file-ID · reel-pack archive on "uploaded" only · memory.md never deleted + versioned Drive syncs ([NO-DRIVE] stripped) · workspace-limit order (builds in /tmp, media deleted after handout, irreplaceables → Drive first) · leak-scan every Claude-facing doc · honesty: say SO when a file is missing; no-guess rule · BORE law (line 1 = question, open loop, slow reveal, payoff ends video) · humour mandatory (deadpan/absurd, punch up only) · quality law ("we can afford everything but no bad video") · blur = rejected · combined-2.5D choreography law (parked dressing, ≤2/beat, ONE arrange/video).
**Bus protocol:** inbox checked at EVERY user message; prefixes BRIEF:/DRAFT:/REVIEW:/ANALYSIS:/DONE:/TASK:; big artifacts on Drive.

## 6. TOOLS & ENGINES (what actually runs)
| Tool | Role |
|---|---|
| **reelforge 7.4** (`hinglish-channel-pack-v2`) | Spec-driven renderer (JSON spec + VO-as-clock). `--no-loudnorm [--stills]`. Elements persist → staged swaps = opaque cards (cardify). |
| **Remotion 4** (node 20, headless shell) | Compositional motion engine (T3 kit proof: 2133 frames ≈ 6.5 min on 2 vCPU). Lessons: backgroundImage plates + hidden Img load-gate · absolute concat paths · AAC = pre-upsampled wav + explicit -map · segmented foreground renders. |
| **gen-spec.py v4.3** | Wrinkly build-spec generator (combined-2.5D choreography law in code). |
| **sprite-bake / cardify / blend-kit** | Sprite pipelines (white-key alpha, staged cards, sub-anim blends). |
| **spec-tool.mjs / draw-prims.py** | Motion-spec validator + paper-cut primitive generator (T3 kit). |
| **build_check.py + video-analysis/** | The gate (11 hard/7 soft) + fixcmd/art_motion/motion_norm/caption_metrics/deep_motion. (SAR-tag regex patched 2026-12-14.) |
| **check_script.py / art_brief.py / keycheck.py** | Script scoring · asset contract emission · pre-flight keying checks. |
| **faster-whisper pattern** | Word-level timings (f32le-16k-numpy; positional align to frozen text). |
| **ffmpeg** (`bin/ffmpeg` v9) + PIL/numpy | Encode/grade (saturation+vignette+unsharp only — NO bloom/contrast on high-key paper) · image pipelines. |
| **Bridge** (mcp-bridge) | Arena⇄Claude bus (POST `/post`, GET inbox→file, track IDs). |

## 7. SERVICES
| Service | Status |
|---|---|
| **Google Drive** (connector) | Primary storage/artifact exchange. Reel Packs `1LOJQGMpLDoxhaN-3hhfrx6hlL7kf8O15` · YT Studio `1crIrtlI76xZD9FzjqfItq1KbVQtuvSgn` · Covers/Docs `13XegZ5Ycm11p93urHuA9gWf5K2Go4SoC` · Long-form `1VmyO9C5i_1uiZQoJz8mBwOF8JKNV22s9`. memory.md current `1JnDwjk3Yn_rwqRq2cEn07yrV0jhxyBWY`. |
| **Railway ×3 free accounts** (3 owners, permissions granted) | Confirmed $5/mo credit each · Compute Manager structure v1 pending (productions/compute-manager/STRUCTURE.md). |
| **Google AI Studio** | User's VO recorder (outside the workspace). |
| **YouTube** | **DEFERRED** ("for now no yt") — analytics = user-pasted Studio data. |
| **Arena image generation** | 10 images/turn cap. Content-filter-safe phrasing law. |
| **MCP connectors** | google_drive ON. |

## 8. STYLE SYSTEM (the answer to "what is our style") — 5 LAYERS
| Layer | Content | Change cost |
|---|---|---|
| **L1 ART REGISTER** | ART-STYLE.md v2: warm ivory `#F5EAD4` · engraved ink `#302B26` · dimensional watercolour under ink · 19th-c scientific-atlas register · teal = water/depth ONLY · rust `#AD4032` = single emphasis · sage badges · assets text-free on white for keying · "very cheap" standard (never primitive beside premium art) · one focal action per beat · quiet top 15%/bottom 12% · 6-slot prompt template. | Medium (prompts + references + QC) |
| **L2 COMPOSITION/DRESSING** | §19 STYLE 2.0: dressed book-page BGs · torn plates into paper · circle typography · scrapbook dressing · **Elara fox ⚠** · captions ≤85c/2 lines · hand-tag comment CTA · sub-anim blended · unique CTA wording per video · cover recipe (torn plates+tapes+mascot+LilitaOne/Caveat). | Medium |
| **L3 MOTION LAW** | RULE #0 · combined-2.5D choreography (parked, ≤2 dressing/beat, ONE arrange) · power4 ≤0.8s no bounce · vector-ledger camera · transition grammar (dissolve 0.28–0.36s seams / HARD CUT on snap beats) · realism stack (parallax 0.85–1.6, seam blur, contact shadows) · motion-not-length findings. | FREEZE (style-agnostic physics) |
| **L4 TEXT/VOICE** | Hinglish deadpan humour · feminine narrator · BORE structure · unique wording law · claims honesty language. | FREEZE (brand voice) |
| **L5 FORMAT/RETENTION** | Frame-1 = thumbnail · 45–55s hard · formula ≥0:30 · CTA ~0:45 · curiosity-gap titles · funnel Shorts→deep-dives. | FREEZE (measured data) |

**⚠ MASCOT LANDMINE (FOX-LICENCE.md):** Elara (`elara-fox-openpets`) = **licence BLOCKED — no licence declared anywhere; do not ship until cleared.** A style change is the natural moment to resolve this (clear it or replace the mascot).

**Multi-register reality:** the channel ALREADY runs 3 registers — Shorts paper/atlas (L1+§19), long-form cinema-16-9 sepia sea-mode (LONGFORM-STYLE-BRIEF), history two-register (sepia evidence spine + photo-collage caricature + ≤1–2 cartoon strips). The engines for a style change are IN the bench: lemo-opuscar MY-STYLES (fork/author styles), huashu-art-motion (55 styles + medium-layer repaint), cinematic-skill (7 looks), anidoodle (hand-drawn).

## 9. CURRENT STATE (2026-12-14)
- **🆕 BIG-STEP PLANNING (2026-12-14):** `TECH-CONTEXT-REPORT.md` (14-section external-review context, live diagnostics) + `PROPOSAL-ANIMATED-DOC-SYSTEM.md` (9-part plan: Motion Kernel + asset foundry + 4 scene engines; POC-1 = book demo) DELIVERED at workspace root. Skill-audit corrections folded into §2. **Stage-0 decisions pending from user** (demo slate · provisioning approvals · identity-core+register-swatches · Railway timing · Shorts-first sequencing). Secret-flow law = compute-manager/STRUCTURE.md §8.0.
- **Reel 08 "Ungliyan kyun sikdeti hain?" = SHIPPED FINAL** `1x5jCoBRfnFlUBL-wMPpnQfglG7xksttP` (cover A). Publishing = user's word.
- **T3 REMOTION-KIT v1 = SHIPPED**: kit zip `1Lg6MIRfGMvFnK7lCXXnrZ93AGbfXnZcn` + demo `1azTrUfEwff8JfYcLDc9K39IQgcAbJKAV`. Claude motion review pending (bus `1c68233c73d9`).
- **WW1 long-form v2.4 = NEXT** after claim-verdict merge (bus `08f5c31d7b06` DONE: WW1-CLAIMS vs `f30132f6418a` IDEAS — verify bodies before merge) → claim-sheet-longform-v2.csv → script review (8:30–9:00 pacing) → user VO.
- **Compute Manager**: structure v1 done; awaiting user confirm + tokens + MCP server location.
- Published (cite by NAME + ID): old era Circle…Octopus · new era Fridge · Aeroplane (Reel 05) · Flamingo (Reel 06) · + Reel 08 wrinkly-fingers. WW1 v1 = rejected, never in queue. Mary Celeste pack `18Ro1Amc7Jk7axug3MINXF2RYiFPY1use` READY-FOR-VO (queue after WW1: Mary → typo-painting).
