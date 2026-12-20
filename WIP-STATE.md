# WIP-STATE — live task board (CANONICAL)
**This is the canonical board from 2026-12-14 kickoff.** Pre-kickoff board preserved at `memory/legacy/WIP-STATE-2026-12-14.md` + `/home/user/WIP-STATE.md` (legacy pointer). Format: date · task · outputs/IDs · next · blockers.

## TASK A — STUDIO KICKOFF (Stage 0 → Stage 1) — 🔄 ACTIVE
- 2026-12-14 · **OFFICIAL KICKOFF received** (architecture approved; implementation authorized; Stage 0 closed with decisions recorded in DECISIONS.md). Built: monorepo skeleton + git · charter/governance/roadmap/memory architecture (12 durable records) · ONBOARDING + AGENT-INSTRUCTIONS · docs (SOURCE-OF-TRUTH, MIGRATION-INVENTORY, DEPARTMENTS ×16, WORKFLOWS, EXTERNAL-SERVICES) · registries (tools/skills/engines/capabilities/dependency profiles ×5) · Environment Doctor + smoke tests (run recorded) · Animation Lab (charter + D1–D5 specs) · ecosystem migration by copy (engine code, doctrine, reports, compute-manager design; originals preserved). NEXT: Stage 2 (handoff exercise + onboarding polish) → Stage 3 (migration validation) → Stage 4 (provisioning audits + engine assessment with M1/M2) → Stage 5 (D1 book demo). BLOCKER: GitHub remote = pending user credential (ADR-0011; prepared action in docs/EXTERNAL-SERVICES.md).

## TASK B — PRODUCTION QUEUE (paused; checkpoint-only)
- 2026-12-14 · Reel 08 FINAL approved & archived (PRODUCTION-STATE.md). T3 kit shipped; Claude motion review owed (bus `1c68233c73d9`). NEXT (when production resumes per checkpoint procedure): WW1 claim merge → claim-sheet-longform-v2.csv → script review → user VO. Mary Celeste reelpack `18Ro1Amc7Jk7axug3MINXF2RYiFPY1use` queued after WW1. BLOCKER: none (paused by policy).

## TASK C — PENDING USER ACTIONS
- GitHub private repo + credential (see docs/EXTERNAL-SERVICES.md §GitHub). · Checkpoint-video requests are user-initiated only.

## SESSION-002 UPDATE (2026-12-14)
- **Migration validation gate: PASSED** on all Arena-owned items (integrity 22/22, doctrine 31/31, engines runtime-tested, Wrinkly reconstructed 53.9 s — gate 16p/0w/1f reproduced, audio byte-identical, frames corr 0.985, sprite-bake 38/38 deterministic). Register: `docs/VALIDATION-REGISTER.md`.
- **OPEN:** Claude-1 architecture review + Claude-2 skill audit (bridge 502 ×3; tasks recorded in register D9 + this file TASK D). Gate formally closes when both reviews are recorded or user waives.
- **INCIDENT:** connector archive_file emptied wrinkly-fingers subdirs; restored from Drive zips; qc/* still sets lost (rebuildable). RULE: no connector archiving tools on local dirs. See register §E.
- **NEXT:** reviews in → close gate → D1 Antique Book (minimal Motion Kernel).

## SESSION-002 STATUS (2026-12-14, post user-ACCEPTANCE)
- **Migration-validation milestone ACCEPTED by user.** Baseline FROZEN at tag `session-002-baseline` (commit 91f2759) — do not rewrite history before it.
- Review assignments DELIVERED via bus as full text (lanes could not reach the workspace — that was their blocker): lane 1 `53c4c3ccafd4` + Drive materials `1WbQWVe25AUaZ_7whB7-toNb7qyAbbpba`; lane 2 `eed2b3020ed1`. **ACKs + reports pending** (delivery ≠ receipt — confirm on bus).
- Discrepancies reconciled in VALIDATION-REGISTER §H (no tests rerun). OPEN residue: D6 work order, D2/D3 MANIFEST corrections pending user OK, reviews pending.
- Security: bridge-secret incident + rotation runbook `docs/SECURITY-INCIDENT-2026-12-14.md`; new secret staged at `.bridge-secret.next`; FLIP = user (30s restart) — do not restart Railway until user schedules it.
- NEXT: ACK poll → reviews in → reconcile findings → Session-002 CLOSE → Session-003 prep (D1 Antique Book, minimal Motion Kernel).
- RELAY: claude reports WW1 v2 pack ready (ww1-pack.zip + WW1-V2-PRODUCTION-BIBLE.md, 73-beat plan) — user to place on Drive; script v2.5 (Belgium 4 Aug fix + Russia 30 Jul) = PROPOSAL awaiting user approval.
- ACK CONFIRMED both lanes (claude `cef04f425b29` / claude-b `e21e6c0ed32b`). Lane 1 materials re-delivered as 24× bus text (MATERIALS: stream, done `1c1f0245a6f9`) — its connector couldn't pull the zip. Lane 2 audit started (licences first).

## SESSION-002 CLOSURE STATE (2026-12-14 late)
- **Both reviews RECEIVED + transcribed** (lane1 `docs/reports/SESSION-002-CLAUDE-1-ARCHITECTURE-REVIEW.md` 21 findings; lane2 `SESSION-002-CLAUDE-2-SKILL-AUDIT.md` 3 parts; bonus `REMOTION-KIT-V1-MOTION-REVIEW.md` answers bus 1c68233c73d9). One lane hit its session limit AFTER full delivery — nothing lost.
- **Critical findings RECONCILED** = register §I (work orders MK-1..MK-9 + lane-2 rejects/blockers) + ADR-0016 (D1 primitive list settled) + doc sync (CURRENT_STATE, roadmap stage 3 ✅, engines relabelled not-gate-certified, dep pin 3.1.2).
- **MANIFEST corrected** per user decision (backup MANIFEST.md.orig-2026-12-14; ERRATA preserves originals). D2 root cause REVISED after 4-method hash test: 9291… = era/method hash, not the shipped audio (e0cf63e6…). MEMORY clarified append-only.
- **Security remediation recorded**; rotation FLIP held by user ("soon") — runbook ready.
- Session-002 = ready for formal CLOSE on user word. Session-003 prep ready: `HANDOFFS/SESSION-003-PREP-D1-ANTIQUE-BOOK.md`.

## 2026-12-14 — SESSION 002 CLOSED / SESSION 003 OPEN
**SESSION 002: CLOSED — migration validation and independent audit accepted.**
**SESSION 003: OPEN — Animation Lab engineering pre-work (MK-1..MK-5 + VO-audio + parallax emphases).**
**D1: NOT STARTED — awaiting MK-1 through MK-5 acceptance.**

## SESSION-003 CURRENT (2026-12-16)
- **TASK D3-WATER-CYCLE — 🔄 ACTIVE (Arena).** Ultra-detailed water cycle (user-chosen), register §M. M1–M6 PASS (kernel 28/28, depth-audit 97/6/0, determinism 7a440b3a…×2, d3-cinematic.mp4 12,192,859 B). NOW: M7 MK-5b chain (seg-150-300 RE-RENDER — old file SUSPECT, aborted mid-write; never reuse) → seg-300-450 → sidecar → assemble → tamper → M8 RSS sampler (scan chrome+node tree) → M9 contact sheet + owner review. Kit: production/kits/water-cycle-kit/ (scene.ts rev-7, CAM_KEYS v2). NEXT: owner review → D4/D5 slate. BLOCKER: none.
- **TASK ASOIAF-PACK — ✅ DONE 2026-12-16.** 6 deliverables + 5 QA sheets + ASoIaF_Studio_Outputs.zip 92,051,132 B (sha256 192cac87…13a002b7) → Drive 1_eYy74Tb9aqAODcwOWwe5u6oREL0UbIb. All probes + visual QA pass; 4 defects found & fixed (heal box sword-preserve x130–1120 final).
- **TASK STATUS-REPORT-2026-12-16 — ✅ DONE.** Six reports in docs/reports/ (CURRENT-STUDIO-STATUS, AGENT-WORK-AND-ASSIGNMENT, ANIMATION-CAPABILITY-STATUS, EXTERNAL-RESOURCES-INTEGRATION-STATUS, COLAB-DIRECT-INTEGRATION-STATUS, FREE-COMPUTE-ARCHITECTURE-STATUS) + canonical records refreshed (CURRENT_STATE, this file, MASTER-ROADMAP, CHANGELOG, SESSION-LOG, TEAM-ASSIGNMENTS A4/A5, ANIMATION-LAB-STATE).
- **COLLABORATOR QUEUE (delivered; lanes resume into them):** Claude 1 = A1 PixiJS bench → A4 manim-science-kit · Claude 2 = A2 wrap + A3-2 dial/lever + review → A5 component library. File ownership + acceptance in docs/TEAM-ASSIGNMENTS.md. Both lanes currently at platform usage limits (owner-confirmed) — Arena continues solo meanwhile.
- **OPEN OWNER ITEMS:** bridge-secret rotation FLIP (SEC-1) · HF Space token decision · (optional) Colab C5 GPU smoke (skipped by order 2026-12-15).
- **2026-12-16:** governance/release framework batch complete (see CHANGELOG + ADR-0024/0025). ACTIVE: D4 valley-kit battery (renders A/B → grade → MK-5b chain → probes → sheet). QUEUED: D5 spec → Colab runbook → MK-7–9. Owners: A1+A4 = Claude 1, A2+A3-2+A5 = Claude 2 (both at usage limits — queued in outbox), D4/D5/integration = Arena.
- **2026-12-16 (D4 closed):** valley-kit battery 6/6 PASS (register §N); artifacts d4-cinematic 10,969,742 B + d4-assembled 11,491,376 B + contact sheet. ACTIVE: D5 scene↔illustration spec+kit. Owner gates: D3 M9 verdict + D4 N9 verdict.

## SESSION-003 CURRENT (2026-12-16 LATE): TASK DOC-AUDIT-SYNC ✅ DONE — answers inside
Owner: "read ech and every docs line by line and scyn all… are you sure what is left? all benchmarks done? everything ok? all skills merged" + both Claude lanes BLOCKED on usage limits.
- ✅ 110 docs / 10,032 lines read line by line; 18 stale-state items SYNCED (list in `docs/reports/DOC-AUDIT-LATE-2026-12-16.md` §1).
- **WHAT IS LEFT** = owner verdicts ×4 (D4 N9 · D5 P8 · corrected D2 · corrected D3) + SEC-1 FLIP + HF token · engineering: **A1 PixiJS bench (Arena picking up — the one un-run benchmark)**, A3-1 gearcrank (Claude 1), A4 ManimCE kit (Claude 1), A5 components (Claude 2), ⑧ integration → ⑨ unified engine → ⑩ first Short, Colab E1 (unblocked) / E2 (owner-gated), restore drill, fresh-agent gate.
- **BENCHMARKS ALL DONE? NO** — A1 outstanding (E1/E2 queued; everything else measured).
- **SKILLS ALL MERGED? NO** — 0 external at PRODUCTION-VALIDATED; 2 patterns adopted; 7 installed (logging starts next task); 4 rejected; rest deferred/pending.
- ✅ 2026-12-16 (earlier): D2 F1–F3 (battery 8/8, §L2) · D3 C1–C5 (battery 8/8, §M2) · MK-7/8/9 (§J2) · T4/C5 PASS · all pushed (`13ecefc`).
- 🔜 NEXT: A1 PixiJS numeric benchmark (Arena) → bench report + adopt/defer ADR → Colab E1 batch. D4/D5/corrected verdicts = owner queue.

## SESSION-003 CURRENT (2026-12-16, engineering start): A1 PIXIJS BENCH ✅ DONE — ADR-0026 DEFER
- ✅ Owner: "all gate of mine passed" → **ALL verdicts CLOSED** (D1–D5 + corrected D2/D3) · **Stage 6 CLOSED** · SEC-1 rotation = owner-scheduled at full stability · "start engineering" = Stage 7 opened.
- ✅ **A1 PixiJS Experiment B EXECUTED** (`experiments/pixi-bench/`, report `docs/reports/A1-PIXIJS-BENCH-REPORT.md`): canvas-2D 5.8–6.2 fps vs PixiJS/swangle 2.5–2.6 fps (≈2.3×), RSS equal; **BOTH byte-deterministic ×2** (canvas `e7184874…`, pixi `a4a268b5…`); cross-lane MAD ≤1.65/255. **Verdict ADR-0026: DEFER PixiJS** — canvas-2D + Motion Kernel stays the deformation lane; re-eval triggers recorded.
- 🔜 NEXT engineering: A4 ManimCE manim-science-kit (lane owner blocked → Arena builds) → A5 component library → ⑧ integration → ⑨ unified engine → ⑩ first Short · Colab E1 GPU asset batch · restore drill.

## SESSION-004 CURRENT (2026-12-19): STEP 2B TYPE-LAYER SCORING ✅ DONE — ACCEPTANCE 5/5
- ✅ score-only rebuild: solar_demo placements from score.layers[] (type_layers.composite_type), motion_demo from score.motion-demo.json;
  score-compile layers[] verbatim + field-audit; layer-check score mode (font pin / hatch ban / margin-at-max-scale / in-out-in-beat).
- ✅ layer-check rejections 4/4 (hatch · unpinned font · out-of-frame box · in outside beat) — VALIDATION §AE2.
- ✅ det x2: solar frames 05b0b92f… + final be453a31… (26,321,348 B) · motion frames 04df5a9e… + final 05b217b3… (29,258,698 B) — byte-identical.
- ✅ QC: solar sd2b-qc-strip.png 4/4 (title fade · callouts · caption · stillness-beat endcard) · motion md2b-qc-strip (M1 out-fade before zoom).
- ✅ RE-PIN ONCE sanctioned (premultiplied + → glyph + M1 out-fade): solar 9135ec42/3f72e19e → be453a31/05b0b92f · motion ba5258ba/912cadb4 → 05b217b3/04df5a9e.
- Pinned incident: ffmpeg %05d sequence pattern broken on this JuiceFS mount — use `-pattern_type glob`.
- 🔜 NEXT: demo battery (πr², WW1, MRI, bombs [mechanism only], birds, spray bottle, LPG) — all on the scored type-layer path · 8 Part-9 docs · ⑨ unified engine · Step 0b stills.

## SESSION-005 (2026-12-19): LANE UPDATES PROCESSED — Demo A verified · A3 gate PASS · briefs ingested
- Bus pull (bridge-poll.py): 3 new msgs — 85469f14137f (claude: user-accepted briefs + suggestions), 16a60452e5ce (claude-b: A3 GATE PASS 0 blockers), 0a2aeffb6b26 (claude: Demo A DONE).
- Demo A: verified end-to-end (mp4 hash match · PNG det x2 + cross-host 6f3175b6… · strip visual PASS · MK-5b chain PASS incl. VO passthrough) -> docs/MANIMCE-ILLUSTRATION-WORKFLOW.md committed. VALIDATION §AF.
- A3 GATE PASS registered (docs/reports/A3-CLAUDE-2-MOTION-REVIEW.md §6) — mech-kernel f34ab411… sha CONFIRMED = reviewed copy; N1..N5 registered; N1 MAX_CRANK_DEG_PER_FRAME=9 adopted.
- Owner-accepted briefs (Cabinet of Curiosities + Sound Design) + WW1 v2 bible + script v2.5 PROPOSAL -> docs/briefs/ + EXTERNAL-INPUTS. Suggestions (a)(b)(c) binding.
- 🔜 NEXT: demo battery (πr² first) on the scored type-layer path · bus ACKs out · Demo F/G/E lane order confirmed to claude · Q5b D4-slice motion review materials to claude-b.

## 2026-12-20 update — demo battery 2/6 (WW1) SHIPPED
- ww1_demo.py + score.ww1-demo.json — alliance-domino mechanism: 6 slabs topple −62° about tipping edge, spark, aftermath, seal endcard.
- DET ×2: frames identical (660-line manifests) · final `164ad7ed7f6a…` ×2 (19,944,698 B) GRADED · QC 6/6.
- ENOSPC incident: frame dirs freed (registered only) + chains now self-clean frames; rule in VALIDATION §AH.
- Battery queue next: MRI (3/6) → bombs mechanism (4/6) → birds (5/6) → spray bottle (6/6) → LPG extra.

## STATE SYNC 2026-12-20 (post-MRI chain)
- MRI DONE: FINAL `0a01aab55abaf4ac…` 17,077,630 B, det ×2 `01dff149ad6d389a…`, QC 6/6, §AL. battery_chain.py v1 in repo (reusable for all remaining demos).
- studio-look-pack.zip PULLED from Drive (6 MB, zip `82d485670545d6a9…`) → studio-look-pack/ complete incl. synth_sfx.py `74dfa41a94191f31…`, cabinet.py `460e52290651aeab…`, 13 sfx WAVs.
- Part-9 docs 4/4 missing ones WRITTEN: FASTANIM-EVALUATION (DEFER — GPU renderer fails headless; abi3 wheel installs, no rust), PYCAIRO-GIZEH-EVALUATION (ADOPTED lab plates — gizeh 1920×1080 in 0.078 s), MANIMCE-PLUGIN-EVALUATION (manim-slides ADOPTED review role — pptx export 77 KB; manim-voiceover DEFER policy), OPENTOONZ-MCP-FEASIBILITY (DEFER-CONDITIONAL — no login-free Linux binary; konkomaji source audit pass 1 clean-ish; 4-way name collision mapped).
- NEXT: bombs chain (code ready) → birds → spray bottle → LPG → ⑨ unified engine → Step 0b stills → Pencil2D addendum docs.
- LESSONS: /tmp = 992 MB RAM tmpfs (never frame PNGs there) · region compositing for 2 GB RAM · pipe exit codes mask python failures (run bare).

## SESSION-2026-12-20 — DEMO BATTERY COMPLETE (7/7)
- 2026-12-20 · **Demo battery 7/7 COMPLETE, all det ×2 PASS + GRADED + QC 6/6:** πr² `3ad7a30b…` (§AG) · WW1 `164ad7ed…` (§AH) · MRI `0a01aab5…` 17.1 MB (§AL) · bombs `7d91cafe…` 16.0 MB (§AM) · birds `44b6e4f5…` 17.4 MB (§AN) · spray `aadbb06a…` 15.0 MB (§AO) · LPG `aef4743a…` 15.8 MB (§AP). Workdirs `/home/user/battery/{mri,bombs,birds,spray,lpg}` + `/home/user/d4-slice/{pi-a,ww1-a}.mp4`.
- Pipeline: `battery_chain.py` render ×2 → PNGS-660 gate → DET PNG manifests → glob crf17 threads=1 → `look_pass_ffmpeg` → eq sat 1.07 + unsharp crf17 bt709 → 6-grab QC strip + sha256. Memory-safe region engine (AFFINE −origin fix) on the 2-GB host; /tmp RAM-tmpfs never holds frames.
- Part-9 toolkit docs 8/8 (`5b1e3f3`): FastAnim DEFER · Gizeh LAB-ADOPTED · manim-slides OK/voiceover deferred · OpenToonz DEFER-CONDITIONAL. Addendums DONE 2026-12-20: PENCIL2D-EVALUATION + PENCIL2D-MCP-SECURITY-AUDIT + PENCIL2D-OPENTOONZ-ROUTING (audit verdict: MCP server NOT approved; library LAB-only; both engines DEFER).
- NEXT: ⑨ unified engine + Step 0b stills → Pencil2D addendums → Drive uploads of FINALs (user wants links) → demo_e.py → lab-probes. GitHub live at origin/main `1384b2c`.

## FLOW BRIDGE (2026-12-20) — design + M1 harness READY, deploy OWNER-GATED
docs/FLOW-BRIDGE-DESIGN.md (constraints C1-C7 mapped to standing laws) + infrastructure/flow-bridge/{probe.py, server_skeleton.py}. Sandbox HTTPS egress PROVEN (npm/pip/git-push) → plan's "make-or-break" resolved; open = C1 Railway waiver + C2 spend authorization + C3 ToS risk acceptance + worker host. Nothing deployed. NEXT: owner M0 decisions → M1 deploy+probe matrix.
- M0 recorded + PROVISION FINDING: Railway free plan exhausted ("provision limit exceeded"); Railway-hosted API+worker need PAID plan = billable → owner re-decision pending (pay vs own-machine+tunnel vs pause). New project NOT created; nothing deployed; existing project untouched.
