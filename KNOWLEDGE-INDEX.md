# KNOWLEDGE INDEX — where everything lives
Navigation map for agents. If you need knowledge, find it here first. Update this index when knowledge moves.

## This repository (canonical for owned code & knowledge)
| Knowledge | Location |
|---|---|
| Charter / start here | `README.md`, `ONBOARDING.md` |
| Laws & governance | `PROJECT-GOVERNANCE.md` |
| Roadmap & status | `MASTER-ROADMAP.md`, `CURRENT_STATE.md`, `WIP-STATE.md` |
| Decisions (ADRs) | `DECISIONS.md` |
| Production state & reel archive | `PRODUCTION-STATE.md` |
| Animation Lab & capability releases | `ANIMATION-LAB-STATE.md`, `labs/animation-lab/` |
| Departments (16) | `docs/DEPARTMENTS.md` |
| Workflows (production v2, lab release, checkpoint) | `docs/WORKFLOWS.md` |
| Source-of-truth hierarchy & conflicts | `docs/SOURCE-OF-TRUTH.md` |
| Migration inventory (paths/versions/licences) | `docs/MIGRATION-INVENTORY.md` |
| External services & auth | `docs/EXTERNAL-SERVICES.md` |
| Channel doctrine (style, motion, captions, retention, voice) | `docs/doctrine/` (migrated CONTENT-SEA) |
| Pre-kickoff technical reports & animation proposal | `docs/reports/` |
| **2026-12-16 status reports** (audit, agent work/assignments, animation capability, external resources, Colab direct, free-compute) | `docs/reports/CURRENT-STUDIO-STATUS-2026-12-16.md` + siblings `*-STATUS.md`, `AGENT-WORK-AND-ASSIGNMENT-REPORT.md` |
| Tools / skills / engines / capabilities | `registry/*.md`, `registry/dependencies/` |
| Environment validation | `tools/environment_doctor.py` |
| Benchmarks / experiments / failures | `BENCHMARK-ARCHIVE/`, `EXPERIMENT-LOGS/`, `FAILURE-ARCHIVE/` |
| Handoffs | `HANDOFFS/` |

## Legacy workspace (preserved; authoritative history 2026-12-06 → 2026-12-14)
| Knowledge | Location |
|---|---|
| Full production log (134 KB daily entries) | `/home/user/MEMORY.md` (+ frozen copy `memory/legacy/MEMORY-2026-12-06-to-14.md`) |
| Pre-kickoff task board | `/home/user/WIP-STATE.md` (+ frozen copy `memory/legacy/WIP-STATE-2026-12-14.md`) |
| Workspace/workflow/tools audit | `/home/user/SYSTEM-INVENTORY.md` (copy in `docs/reports/`) |
| Channel doctrine source | `/home/user/hinglish-channel-pack-v2/CONTENT-SEA/` (30 docs + `tools/`) |
| Pack guide & handovers | `/home/user/productions/reference/` (PACK-GUIDE, CLAUDE-HANDOVER-COMBINED, briefs) |
| Production kits | `/home/user/productions/wrinkly-fingers/` · `/home/user/productions/airplane-remotion-kit/` |
| Skill repos (third-party, pinned in `registry/skills.md`) | `/home/user/productions/reference/skills/` |
| Compute-Manager design | `/home/user/productions/compute-manager/STRUCTURE.md` (copy in `infrastructure/`) |
| WW1 long-form pre-production | `/home/user/productions/ww1-start/` |

## Google Drive (artifacts; cite by NAME + ID)
| Knowledge | ID |
|---|---|
| Reel Packs (finished videos + reelpacks) | `1LOJQGMpLDoxhaN-3hhfrx6hlL7kf8O15` |
| Docs folder (memory snapshots + reports + proposal) | `1crIrtlI76xZD9FzjqfItq1KbVQtuvSgn` |
| Authoritative memory snapshot (2026-12-14) | `1mljZFAVFb1nOC2m7sAbIrC7lp3esyp9z` |
| Long-form folder | `1VmyO9C5i_1uiZQoJz8mBwOF8JKNV22s9` |
| YT Studio folder (docs/memory snapshots + Studio sheet lives here) | `1crIrtlI76xZD9FzjqfItq1KbVQtuvSgn` |

## Live services (see docs/EXTERNAL-SERVICES.md)
MCP server (live, untouchable) · Arena⇄specialist message bridge · Google Drive connector · built-in image generation · Railway CLI (3 free workspaces, tokens = operator-injected) · user-recorded VO process.
- **Governance & release framework (2026-12-16):** `docs/FUTURE-ORGANISATIONAL-TRANSITION.md` (transition plan) · `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md` (evidence gates) · `docs/ANIMATION-LAB-CHARTER.md` (permanent Lab charter) · `docs/RELEASE-MANAGEMENT.md` + `VERSION` + `RELEASE_NOTES.md` + `docs/releases/` (release system, pre-1.0.0) · `docs/SKILL-UTILISATION-REGISTER.md` · `docs/ASSET-FOUNDRY-REGISTER.md` · `docs/reports/DOC-CONSISTENCY-REPORT-2026-12-16.md`. DECISIONS ADR-0024/0025.
- **QC/regression tooling (2026-12-16):** `production/engine/gate-profiles/{d2,d3,d4,d5}.json` + `run-gates.py` (battery runner) · `det-harness.py` (determinism) · `docs/COLAB-RUNBOOK.md` (T4 jobs) · audit trail `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.
