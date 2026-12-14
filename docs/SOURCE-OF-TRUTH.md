# SOURCE OF TRUTH — hierarchy & conflict handling

## Hierarchy (highest authority first)
| # | Source | Canonical for | Authority |
|---|---|---|---|
| 1 | **The User** | creative direction, approvals, locked laws, narration, publishing | supreme |
| 2 | **This repository** (`curiosity-explained-studio`) | owned code, studio knowledge, laws, roadmaps, state records | canonical for what it owns |
| 3 | **Google Drive** | large production artifacts (videos, VOs, reelpacks, memory snapshots) | canonical for artifacts (cite NAME + ID) |
| 4 | **Live services** (MCP, bridge, connectors) | communication & external operations | operational reality; capabilities per `registry/capabilities.md` |
| 5 | **Legacy workspace** (`/home/user/...`) | pre-kickoff history (2026-12-06 → 2026-12-14) | authoritative HISTORY; frozen copies in `memory/legacy/` |
| 6 | **Agent conversational memory** | nothing | **never authoritative** — always write durable records |

## Rules
- For **owned code & knowledge created from 2026-12-14**: this repo wins. If the legacy workspace disagrees, the repo's version is current and the legacy copy is history.
- For **production history before 2026-12-14**: legacy records (`memory/legacy/`, `/home/user/MEMORY.md`) win until migrated; `docs/MIGRATION-INVENTORY.md` tracks migration status.
- For **artifacts** (video/audio/image files): Drive wins; the repo stores manifests + IDs, not the bytes.
- For **service capabilities in your current environment**: `registry/capabilities.md` + Environment Doctor output win over any document claim. Label discrepancies `[Unknown]` and report them.
- **Conflicts between two sources:** record both, label both with provenance, and TELL THE USER — never silently pick (governance §2).
- **Never silently overwrite** an older authority: supersede with a dated entry + preserve the old version (git history / Drive snapshot / comment-marked file).

## What lives where (quick answers)
- "What are the laws?" → `PROJECT-GOVERNANCE.md` + `docs/doctrine/`
- "What's the current status?" → `CURRENT_STATE.md` + `WIP-STATE.md`
- "What was decided?" → `DECISIONS.md`
- "How do I produce a video?" → `docs/WORKFLOWS.md`
- "What can I use here?" → `registry/capabilities.md` + `tools/environment_doctor.py`
- "What happened in the old days?" → `memory/legacy/` + `KNOWLEDGE-INDEX.md`
