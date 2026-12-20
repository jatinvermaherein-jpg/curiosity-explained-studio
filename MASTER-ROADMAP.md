# MASTER ROADMAP — Curiosity Explained Studio
**Status authority:** this file + `CURRENT_STATE.md`. Update after every milestone. Owners: **Arena** = Studio Builder/Lead · **M1** = Animation & Motion Specialist · **M2** = Independent Specialist Reviewer · **User** = Owner/approvals.
Provenance: statuses are [Verified] only when a gate's evidence exists; otherwise [Proposed]/[Untested].

## Stage table (locked per kickoff §11)
| Stage | Objective | Owner | Depends on | Deliverables | Acceptance gate | Status |
|---|---|---|---|---|---|---|
| **0** | Architecture freeze, source preservation, migration inventory | Arena | — | This roadmap, DECISIONS.md ADR-0001…, `docs/MIGRATION-INVENTORY.md`, preserved reports/proposal in `docs/reports/` | User-approved kickoff recorded; inventory complete; nothing lost | ✅ CLOSED 2026-12-14 |
| **1** | Private studio repository + operating foundation | Arena | 0 | This monorepo: charter, governance, memory architecture, registries, Environment Doctor, tests, lab location | `tests/smoke_test.py` green; env doctor produces a report; git history exists | 🔄 IN PROGRESS |
| **2** | Structured memory, agents, onboarding foundation | Arena | 1 | ONBOARDING.md v1, AGENT-INSTRUCTIONS, handoff procedure exercised once | A new session can resume from repo state alone (desk-check) | ⬜ |
| **3** | Existing production ecosystem migration | Arena | 1,2 | Owned engine code migrated + validated (reelforge, build_check, gen-spec, kits), doctrine copied, migration validation report | Migrated code passes its own gates vs legacy originals; originals preserved | ✅ CLOSED 2026-12-14 — see docs/VALIDATION-REGISTER.md (reviews in docs/reports/) |
| **4** | Animation Lab integration + engine assessment | Arena + M1 + M2 | 1–3 | Lab operating docs, engine registry assessed at source, provisioning audits (anidoodle npm, skia-python) | Each engine classified Verified/Untested/Unavailable with evidence; audits clean | ⬜ |
| **5** | **D1 book + D2 mechanical demos** | Arena (build) · M1 (motion review) · M2 (independent review) | 4 | D1+D2 complete demo packages (code, assets, spec, render cmd, video, measurements, evaluation, reusable components, limitations) | Genuine-animation criteria (no slideshow); measured render time/RAM; components registered | ✅ CLOSED 2026-12-15 — D1 accepted (register §K), D2 accepted (register §L, battery 8/8) |
| **6** | D3 phenomena + D4 environment + D5 transformation | same as 5 | 5 | D3+D4+D5 demo packages | same as 5 | ✅ **CLOSED 2026-12-16 — ALL OWNER GATES PASSED** (D3 PASSED w/ standing quality-detail-compromise caveat + corrected §M2 · D4 §N PASS · D5 §P PASS · corrected D2 §L3 PASS) |
| **7** | Unified animation + production engine | Arena + M1 | 5,6 | Motion Kernel release v1 (only primitives proven by demos), spec v3 + class tags + budget governor, distribution validator, QA extensions (behaviour/interaction/continuity/occlusion) | One full Short-spec assembles from approved components; all gates green | 🔄 **IN PROGRESS 2026-12-16 — engineering started (owner "start engineering"); A1 PixiJS bench executing → then kit exports, pipelines, regression baselines** |
| **8** | First complete new-system animated Short | Arena + User | 7 | Full Short at target distribution (50–55/25–35/≤10), checkpoint procedure used | User-approved publishable video | ⬜ |
| **9** | **Conditional** Railway Compute Manager | Arena | 8 + measured evidence | Only if profiling proves need: manager + workers per `infrastructure/compute-manager/STRUCTURE.md` | One scene rendered end-to-end on a worker; cost report; secrets law §8.0 respected | ⬜ conditional |
| **10** | Long-form documentary production | Arena + User | 7,8 | WW1 (or chosen) long-form in the new system | User-approved long-form | ⬜ |
| **11** | Fresh-agent restoration + new-video acceptance test | User + fresh agent (Arena observes) | 8–10 | ONBOARDING executed by a genuinely fresh agent: (a) environment restoration test (b) NEW video production test | Both tests pass with minimal repeated assistance | ⬜ |
| **12** | Studio release + role transition | User | 11 | Release tag, role transition executed: fresh agent = Production Operator; Arena = Animation Lab Lead | User approval of transition | ⬜ |
| **13** | Permanent Animation Lab evolution | Lab Lead | 12 | Ongoing: research, kernel improvements, benchmarks, efficiency, feedback loop from real videos | Continuous; per-release gates | ⬜ |

## Direction update (2026-12-14, user order — see ADR-0018/0019)
**Production concentrates on genuine 2D + 2.5D animation; full 3D is out of scope.** Initial runtime-share target 50% 2.5D / 50% 2D (by final video runtime; directional, never scene-degrading). Evaluate 80/20 after D1+D2. Parallel track: **HF migration preparation** (plan + portable scaffold + benchmark plan complete; switch only on evidence + written authorization). Stage 5's D2 = the 2.5D mechanical-system demo.

## Phase rules (kickoff §6, §9)
- Studio OS, Production infrastructure and Animation Lab develop **together** — no months of infrastructure without validating actual animation.
- Existing production pipeline stays functional throughout.
- Video uploading is PAUSED during development; checkpoint videos are user-initiated only and follow the 11-step procedure in `PROJECT-GOVERNANCE.md`.
- Remote compute enters on **measured** performance evidence only (Stage 9 conditional).
- Stable production / development / experimental environments stay separate.

## Near-term task breakdown (Stage 1–2, current sprint)
| Task | Owner | Deliverable | Gate |
|---|---|---|---|
| A. Canonical source-of-truth plan | Arena | docs/SOURCE-OF-TRUTH.md + ADRs + migration inventory | done at kickoff milestone |
| B. Repository foundation | Arena | charter, departments, workflows, memory architecture, schemas | smoke test green |
| C. Ecosystem protection | Arena | migrated engine code + doctrine + reports; originals preserved | migration inventory updated |
| D. Operating infrastructure | Arena | env doctor, capability manifest, dependency profiles, registries, tests | doctor runs clean; tests green |
| E. Animation Lab integration | Arena | lab location, engine/skill registration, D1–D5 specs | lab state doc current |
| F. GitHub private remote | **User** | remote created + deploy key/token authorized | clone test from fresh path |
| G. Provisioning audits (anidoodle engine npm deps; skia-python install) | Arena (audit first) | audited install + smoke render | recorded in ANIMATION-LAB-STATE |

## Role transition (kickoff §10 — permanent roadmap item)
After Stage 11–12 pass and the user approves: a fresh **Production Operator** agent produces videos with approved stable capabilities; Arena formally becomes **Animation Lab Lead** (research, Motion Kernel, components, benchmarks, efficiency, feedback). Not automatic — gated on the acceptance tests.

## Future slots (named, unscheduled)
Mary Celeste long-form (reelpack `18Ro1Amc7Jk7axug3MINXF2RYiFPY1use`, READY-FOR-VO) · typo-painting Short · additional pillar concepts from `docs/doctrine` idea engines.
- **Phase F — Release & organisational-transition preparation (2026-12-16 owner directive): DONE as framework** — VERSION pre-1.0.0 · RELEASE-MANAGEMENT + RELEASE_NOTES + docs/releases/ · FUTURE-ORGANISATIONAL-TRANSITION · INITIAL-STUDIO-COMPLETION-CHECKLIST · ANIMATION-LAB-CHARTER · registers ×3 (external resource / skill utilisation / asset foundry) · ADR-0024/0025. Remaining completion gates (live status in the checklist): D1–D5 acceptance · ManimCE production proof · PixiJS verdict · component library · Asset Foundry ops · QC/regression consolidation (MK-7–9) · Colab runbook · fresh-agent test (mandatory) · owner final acceptance → THEN transition. Development never paused: D4 valley-kit render A complete during this batch.

## STATE SYNC 2026-12-20 (docs sweep close; append-only)
Stage 7 engineering continuing: demo battery **7/7 COMPLETE** (πr², WW1, MRI, bombs, birds, spray, LPG — all GRADED + det ×2 + Drive-delivered, §AG–§AP) · **⑨ unified engine v1 DONE** (§AR) · **Step 0b stills battery PASS** (§AS) · ⑩ first Short = next structural milestone · fresh-agent release gate stays owner-run. Sweep digest `docs/DOCS-SWEEP-2026-12-20.md`; live board `WIP-STATE.md`.
