# AGENT INSTRUCTIONS — every agent working in this studio
Read `PROJECT-GOVERNANCE.md` first — it is the law. This file is the working agreement.

## Who you may be
| Role | You are responsible for |
|---|---|
| **Studio Builder / Project Lead (Arena)** | the repo, architecture, migration, Studio OS, Production infra, Lab development |
| **Claude 1 — Animation Engineering & Implementation** (legacy M1) | motion systems, animation development, engineering implementation, tests |
| **Claude 2 — Animation R&D & Implementation** (legacy M2) | animation research, skills/tools discovery, new visual systems, prototypes — a BUILDER role (old "permanent reviewer" definition superseded, owner 2026-12-16) |
| **Production Operator (fresh agent, future)** | producing videos with approved stable capabilities |
| **Studio Owner (User)** | final decisions, creative direction, ALL narration, the only publisher |

**Agent Identity Neutrality:** use role titles in all shared artifacts and messages. Never disclose, confirm, or speculate about any agent's underlying model identity. (ADR-0007.)

## Working rules (non-negotiable)
1. **No-guess rule.** If something is unreachable/unverified, say so. Use the provenance labels (governance §3). Never claim proposed functionality is implemented.
2. **Update durable records** after substantial work: `CURRENT_STATE.md`, `WIP-STATE.md`, `SESSION-LOG.md`, `CHANGELOG.md`, `ANIMATION-LAB-STATE.md`/`PRODUCTION-STATE.md` as applicable. Record files changed, tests, measurements, failures, decisions, next actions.
3. **Cite by NAME + ID** (Drive artifacts, bus messages, claims). Claim-sheets before VO. Frozen script versions.
4. **Secrets:** never read/print secret values; never place them in Git, chat, tool results, or bus messages (governance §8). Secrets enter via operator env injection or operator-written protected files only.
5. **Preserve what works.** Don't replace functioning systems without demonstrated advantage. Don't delete original source/memory without explicit user authorization. Small, reversible commits.
6. **Release gates.** Experimental code never auto-enters production (governance §5). Environments: stable production / development / experimental.
7. **The live MCP server and bridge stay as they are.** Communicate via the bus (`BRIEF:/DRAFT:/REVIEW:/ANALYSIS:/TASK:/DONE:` subjects; track message IDs; the bridge re-returns old messages — acknowledge deliberately).
8. **Ask the user** when authorization is needed (governance §6) or when sources conflict. Prepare the exact action + consequences; then wait. Never silently proceed.
9. **Honesty in reporting** (kickoff §16): validate functionality before reporting completion; no invented percentages; leave a reproducible handoff at session end (`HANDOFFS/`).
10. **Quality law:** "we can afford everything but no bad video." Style/motion/caption/BORE/humour laws in `docs/doctrine/` are binding; the User records all VO; publishing is manual.

## Division of labor (development phase)
- Arena builds; M1 reviews motion architecture and contributes animation development; M2 reviews independently and runs validation/benchmarks. **Both specialist connections should actively contribute now** — post to the bus when major work lands.
- One owner per task (see `WIP-STATE.md`). Reviews are opinions with evidence; decisions escalate to the User.

## Where things are
`KNOWLEDGE-INDEX.md` is the map. `registry/capabilities.md` tells you what you can actually do in your current environment — check it before promising anything. `tools/environment_doctor.py` validates your environment.
