# CURIOSITY EXPLAINED STUDIO
**Private monorepo · the permanent digital animation & documentary studio behind the Curiosity Explained YouTube channel.**

> **Status:** Stage 0/1 — kickoff 2026-12-14 · implementation authorized · production uploading paused during studio development (checkpoint procedure in `PROJECT-GOVERNANCE.md`).
> **Owner:** User · **Studio Builder / Project Lead:** Arena · **Collaborators:** Claude 1 (Animation Engineering & Implementation) · Claude 2 (Animation R&D & Implementation). Future structure (post-acceptance): Animation Lab Lead + separate Production Agent — see `docs/FUTURE-ORGANISATIONAL-TRANSITION.md`.

## What this is
ONE studio with three integrated subsystems — not three projects:

| Subsystem | Purpose | Lives in |
|---|---|---|
| **A. Studio Operating System** | Institutional memory, laws, agents, tools, skills, infrastructure, governance, onboarding | repo root + `docs/` + `memory/` + `registry/` |
| **B. Production Department** | The functioning system that makes Hinglish animated explainers & documentaries | `production/` + `docs/WORKFLOWS.md` + `PRODUCTION-STATE.md` |
| **C. Curiosity Animation Lab** | Permanent R&D: investigate, benchmark, validate, release animation capabilities | `labs/animation-lab/` + `ANIMATION-LAB-STATE.md` |

The Lab develops capabilities → Production uses **approved** capabilities → the Studio OS preserves and coordinates everything.

## SUPREME ACCEPTANCE CRITERION
A genuinely fresh, compatible AI agent — with the necessary connections authorized — must be able to access this private repository, understand the studio, restore its institutional knowledge, tools, engines and skills, validate its execution environment, connect to authorized services, understand current production state, operate the Animation Lab, use approved animation capabilities, execute the production workflow, produce a NEW video to the locked production standards, run quality control, and deliver it for human approval — **with minimal repeated assistance.**

A documentation-only repo does not satisfy this. Unrestorable code does not satisfy it. An agent that can explain but not execute does not satisfy it. **The fresh-agent production test is mandatory.**

## START HERE (fresh agent)
1. `ONBOARDING.md` — the full restoration path (do not skip).
2. `python3 tools/environment_doctor.py` — validate your execution environment.
3. `registry/capabilities.md` — what is Available / Unavailable / Untested / Permission-required **right now**.
4. `MEMORY.md` → `CURRENT_STATE.md` → `WIP-STATE.md` — where the studio stands.
5. `AGENT-INSTRUCTIONS.md` — your role and the working laws.

## Repository map
```
README.md               this charter
ONBOARDING.md           fresh-agent restoration & acceptance tests
AGENT-INSTRUCTIONS.md   roles + working rules
MEMORY.md               COMPACT institutional memory entry point (links, not archive)
MASTER-ROADMAP.md       stages 0–13, owners, gates
PROJECT-GOVERNANCE.md   laws, provenance labels, release gates, checkpoint policy
CURRENT_STATE.md        authoritative status snapshot
WIP-STATE.md            live task board (canonical)
DECISIONS.md            architecture decision records
CHANGELOG.md · SESSION-LOG.md
KNOWLEDGE-INDEX.md      where every piece of knowledge lives
PRODUCTION-STATE.md     production status + reel archive
ANIMATION-LAB-STATE.md  lab status + capability release board
docs/                   source-of-truth hierarchy · migration inventory · departments ·
                        workflows · external services · doctrine (migrated) · reports (preserved)
memory/legacy/          frozen copies of pre-repo production memory (never delete)
registry/               tools · skills · engines · capability manifest · dependency profiles
tools/                  environment_doctor.py and studio tooling
tests/                  non-destructive smoke & structure tests
production/             owned engine source, pipelines, templates, kits (migrated)
labs/animation-lab/     D1–D5 demos · experiments · benchmarks · release gates
infrastructure/         compute-manager design (conditional Stage 9)
HANDOFFS/ · EXPERIMENT-LOGS/ · BENCHMARK-ARCHIVE/ · FAILURE-ARCHIVE/
```

## Provenance labels (mandatory in all records)
`[Verified]` · `[Measured]` · `[User-reported]` · `[Estimated]` · `[Proposed]` · `[Untested]` · `[Deprecated]` · `[Unknown]`
**Never claim proposed functionality is implemented.**

## Ground rules (summary — full text in PROJECT-GOVERNANCE.md)
- Private repository. Credentials NEVER in Git. Large artifacts on Google Drive (linked by ID).
- Existing production pipeline must keep working throughout development.
- Release path for every Lab component: **Experimental → Benchmarked → Validated → Production Approved.**
- Locked editorial/production laws (user-recorded VO only, manual publishing, style laws, BORE/humour law) are preserved unchanged.
- The live MCP server and agent bridge exist and work — **do not rebuild, redeploy, or replace them.**
- Original workspace source material is preserved until migration integrity is validated.
