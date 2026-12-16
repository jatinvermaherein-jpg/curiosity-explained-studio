# SKILL REGISTRY — third-party skill repositories (referenced + pinned, NOT redistributed)
Policy: external repo code is **UNTRUSTED** — audit dependencies and licences before running/adopting anything (governance §6). Skill sets are split by lane per the standing arrangement. Location root: `/home/user/productions/reference/skills/` (legacy workspace).

## Arena bench (audited at source 2026-12-14)
| Skill | Licence | What it actually is | Studio use | Status |
|---|---|---|---|---|
| **anatomy** | MIT | Mechanism-figure engine: isometric SVG machines (40–240+ solids), springs/sliders/hinges/physics, lathe+tube geometry, depth re-sort, geometry+line audit tooling, WebGL FX; 8 examples | Mechanical/mechanism scene engine (D2); adopt audit discipline into QA | [Untested] in our identity |
| **anidoodle** (engine v0.10.2 + guides) | Apache-2.0 | Deterministic code-art/film engine (canvas-core w/ mechanismKit.ts, three-core, determinism gates, SFX synth) + 32 style recipes + machines workflow | Painterly/hand-drawn frame sequences; mechanisms; foley synth | [Untested]; node_modules not installed (provisioning authorized post-audit) |
| **cinematic-skill** | see LICENSE | Skia-Python documentary board engine (one camera over one world; word-timed hits; maps/routes; parallel memory-safe render) | History/documentary 2.5D boards (D4; WW1 at Stage 10) | [Unavailable] until skia-python installed (authorized post-audit) |
| **huashu-art-motion** | see LICENSE | 9 explainer grammars + parametric clip engine + storyboard lint/film_gate/deliver gates + 55 style recipes | Grammar cookbook + QA gate philosophy (renderer not adopted) | [Verified] docs adopted; engine [Untested] |
| **lemo-opuscar** | see LICENSE | 101 film styles, full code-film pipeline (headless-Chrome frames→ffmpeg), music/foley synthesis, MY-STYLES forking | Style R&D + pipeline patterns + audio synthesis reference | [Untested] as pipeline |
| **stick-scene** | MIT | Canvas stick-figure widgets + contact-sheet renderer + motion-glitch detector | QC taxonomy (jump/arm-through-face/squash/pop) adopted into QA plans | [Verified] pattern value |

## Absent / not registered
| Skill | Note |
|---|---|
| algorithmic-art | README only in workspace — implementation ABSENT. Not registered. Re-fetch requires audit. |

## Specialist-side skills [User-reported — not observable from every lane]
channel-claim-sheet · channel-motion-spec · channel-style · hyperframes (Three.js cutaway docs) · ffmpeg-skill · claude-animation-skills · Remotion agent skills. Selection law: use what each video needs; the producer's choice decides. Policy-block: any skill that synthesizes the channel narrator's voice (breaks VO law).

## Pinning
Each repo above is used at the workspace state audited 2026-12-14. Before any adoption milestone, record here: exact version/commit hash, audit result, and the demo that validated it.

## Installed 2026-12-15 (Workstream C — real discovery verified)
| Skill pack | Source | Licence | Status | Discovery |
|---|---|---|---|---|
| explainer-video · animation-principles · chart-animation · animated-infographic · motion-art-direction · remotion-video · javascript-animation | iart-ai/motion-skills | MIT (LICENSE file) | [Installed] 7 packs | `.claude/skills/<pack>/SKILL.md` (Claude Code convention) — layout verified |
| remotion-dev/skills (12+ SKILL.md) | remotion-dev | **NO LICENCE FOUND → all rights reserved** | [Reference ONLY — not copied] | browsed at source |
| remotion-saas · maps techniques (MapTiler/Mapbox) | remotion-dev | n/a | [Quarantined] paid-service guidance — zero-spend | — |
| talking-head-b-roll · repo-launch-video · lower-thirds | iart-ai (MIT) | MIT | [Reference] not relevant to current slate | — |
| haidrrrry/claude-remotion-skill | community | PENDING check (A2) | [Pending A2] | — |
| remotion-media-mcp (stephengpope) | MIT | MIT | [Pending A2 review] KIE API = paid = never called | — |
| agent-video-toolkit (digitalsamba) | MIT | MIT | [Pending A2] selective QC/timing reuse | — |

## Addendum 2026-12-16 (from claude-b A2 report, bus 781ab1c2ea52 — see docs/reports/EXTERNAL-SKILLS-INTEGRATION-REPORT.md)
- The 7 iArt packs in `.claude/skills/` are NOT discoverable from the Claude-side runtime (separate machine; expected) — discovery must be evidenced from the consuming session. [Verified by claude-b filesystem check]
- REAL Anthropic algorithmic-art skill exists at claude-side `/mnt/skills/examples/algorithmic-art` (SKILL.md 20,173 B, generator_template.js, viewer.html, LICENSE.txt = Apache-2.0) — the earlier arena-side copy was a stub. [Verified]
- haidrrrry/claude-remotion-skill = **MIT** [Verified from raw LICENSE] — motion-rule ideas only (our channel = reelforge); adopt nothing without a rules diff. remotion-dev/skills still NO-LICENCE-consistent → REFERENCE-ONLY (matches register verdict).

## Addendum 2026-12-16 (late) — A2 final verdicts (claude-b report committed; supersedes the "Pending A2" rows above)
| Row | Verdict | Status |
|---|---|---|
| haidrrrry/claude-remotion-skill | **MIT [Verified from raw LICENSE]** — motion-rule ideas only; adopt nothing without a rules diff vs our doctrine | REFERENCE (licence cleared) |
| stephengpope/remotion-media-mcp | README-only "MIT", **no LICENSE file** → below our authoritative-file bar; plus KIE paid API path | **EXCLUDED — never invoke** |
| digitalsamba/agent-video-toolkit | MIT [Verified] — **techniques only** (qc.md checks, timing.md budgets); `qc.py` **report-only, `--fix` FORBIDDEN** (it processes VO) | TECHNIQUES ONLY (re-implement) |
| algorithmic-art | real Apache-2.0 original exists claude-side `/mnt/skills/examples/algorithmic-art` (arena-side copy was a stub) | DISCOVERED (re-fetch = audit first) |
