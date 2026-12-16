# PROJECT GOVERNANCE — Curiosity Explained Studio
The law of the studio. Every agent working in this repository follows this document. Locked laws below are **never silently changed** — changes require explicit user authorization recorded in `DECISIONS.md`.

## 1. Roles (development phase, operative 2026-12-16)
| Role | Filled by | Responsibilities |
|---|---|---|
| Studio Owner | **User** | Final decisions, creative direction, approvals, ALL narration recording, the only publisher |
| Studio Builder / Project Lead | **Arena** | Master repo, architecture, migration, Studio OS, Production infra, animation studio development, integration & completion accountability |
| Claude 1 — Animation Engineering & Implementation | **Claude 1** (legacy title M1) | motion systems, animation development, engineering implementation, tests, benchmarks |
| Claude 2 — Animation R&D & Implementation | **Claude 2** (legacy title M2) | animation research, skill/tool discovery, new visual systems, prototypes, implementation |

**Role-definition correction (owner 2026-12-16):** the earlier "M2 = Independent Specialist Reviewer" definition is SUPERSEDED — both Claude collaborators are permanent active builders, never idle reviewers. Future permanent roles (Animation Lab Lead / Engineering & Lab Maintenance / Animation R&D / separate Production Agent) are APPROVED as framework and activate only after initial studio acceptance (§12).

**Agent Identity Neutrality (ADR-0007):** shared documents and the message bus use **role titles only**. Agents never disclose, confirm, or speculate about each other's underlying model identities. This preserves the standing dual-workspace secrecy law.

## 2. Communication & coordination
- Agents communicate via the **existing bridge** (message bus; subject-prefixed messages: `BRIEF:/DRAFT:/REVIEW:/ANALYSIS:/TASK:/DONE:`). The bridge and live MCP server exist and work — **do not rebuild, redeploy, or replace them.**
- Shared state = this repository (owned code/knowledge) + Google Drive (artifacts) + the task board (`WIP-STATE.md`).
- One owner per task. Disagreements between specialists → present options to the User. Conflict rule: where two sources disagree, **tell the user** — never silently pick. Cite sources by NAME + ID.

## 3. Provenance labels (mandatory)
`[Verified]` inspected directly · `[Measured]` benchmarked with recorded numbers · `[User-reported]` stated by the User · `[Estimated]` reasoned inference · `[Proposed]` planned, not built · `[Untested]` present but never exercised · `[Deprecated]` superseded · `[Unknown]` unverified.
**Never claim proposed functionality is implemented.** Say "unknown/unreachable" instead of guessing (no-guess rule).

## 4. Memory & records
- `MEMORY.md` = compact entry point; details live in linked records. Never bloat it.
- Substantial work updates the appropriate durable record: exact implementation status, files changed, tests, measurements, failures, decisions, outstanding tasks, next actions.
- **Never delete or silently overwrite original production memory.** Historical logs live in `memory/legacy/` + workspace + Drive (comment-marked snapshots, kept forever).
- Git history + versioned handoffs in `HANDOFFS/` preserve institutional knowledge. Commits are small, descriptive, and reversible.
- Session ends leave a reproducible handoff (`HANDOFFS/` template).

## 5. Release gates — Animation Lab → Production
Every capability/component moves strictly through: **Experimental → Benchmarked → Validated → Production Approved.**
| Gate | Requires |
|---|---|
| Experimental | Works in a lab demo; documented limitations; never auto-used in production |
| Benchmarked | `BENCHMARK-ARCHIVE/` entry: render time, peak RAM (system + process), asset-prep cost, reusability notes |
| Validated | Independent review (M2 or equivalent) + regression test exists + deterministic re-render check |
| Production Approved | User approval recorded in `DECISIONS.md`; version pinned in `registry/engines.md` |
Regression tests and versioned components are mandatory at the Validated gate. Environments stay separated: **stable production / development / experimental**.

## 6. Authorization boundaries
Authorized without asking: ordinary, reversible, free implementation work after auditing dependencies and licences; non-destructive tests; documentation; local git.
**Explicit user authorization required before:** paid services or spending · accessing another person's credentials · modifying or redeploying the live MCP server · deploying remote infrastructure · destructive operations · deleting original source material · publishing videos · changing locked editorial or production laws. When authorization is needed: prepare the exact action, explain consequences, and wait. **Never silently proceed.**

## 7. Locked production & editorial laws (preserve unchanged)
- **VO law:** the User records ALL final narration; never synthesize, re-record, re-master, resample or loudnorm user VO (standing loudness-waiver at QC).
- **Publishing law:** the User is the only publisher; publishing is manual; uploads to YouTube are paused during studio development.
- **Research law:** claim-sheet with sources before any VO; frozen script versions; user spellings preserved verbatim.
- **Production workflow v2** (binding, `docs/WORKFLOWS.md`): script → user VO → breakdown → open discussion (image-gen plan + skills plan) → mutually agreed visual language → **FULL visual description in text before generating anything** → divide work → build → QC gate → deliver for user approval.
- **Quality law:** "we can afford everything but no bad video." BORE law (curiosity-gap structure) + humour law (deadpan, punch up) + style/caption/motion laws (CONTENT-SEA doctrine, migrated to `docs/doctrine/`) — including BLUR = REJECTED and the proven grade recipe.
- **Identity law:** Vintage Scrapbook / Victorian Field-Journal identity core preserved; controlled register variants allowed per `DECISIONS.md` ADR-0004/0010; character animation is not a production priority.

## 8. Secrets & credentials (secret-flow law — binding at build time)
Three tiers — only the first two are allowed:
1. **Runtime-held (preferred):** secret lives in service env/secret store; tools return capabilities (job IDs, status, links) — never values.
2. **File-held (disciplined):** operator writes values directly into local protected files (`.bridge-secret`, `.railway/`, `google_drive/` creds — all gitignored); agents reference by path and NEVER read/print values into chat, tool results, or logs.
3. **Context-passed (FORBIDDEN):** no secret values in tool results, chat, or bus messages. Agents share **capabilities, never credentials.**
Never put credentials in Git. Do not put user/workspace/service information into URLs, requests, or search queries.

## 9. Checkpoint production procedure (kickoff §9 — mandatory when the user requests a video mid-development)
1. Finish or safely suspend the current development task. 2. Commit all relevant work. 3. Update `CURRENT_STATE.md`. 4. Update `WIP-STATE.md`. 5. Update `MASTER-ROADMAP.md`. 6. Create a checkpoint handoff (`HANDOFFS/`). 7. Identify a stable production release (approved components only). 8. Produce the video using approved production capabilities. 9. Archive the production (`PRODUCTION-STATE.md` + Drive). 10. Record newly discovered technical issues/improvements (`FAILURE-ARCHIVE/` / lab backlog). 11. Return to the exact recorded development checkpoint. The User initiates any production break; ordinary tasks are never auto-interrupted.

## 10. Repository discipline
- Private repository. Source/docs in Git; large artifacts on Drive (referenced by ID); credentials nowhere in Git (`registry/dependencies` profiles restore installs; `tools/environment_doctor.py` validates).
- Third-party skill repositories are **referenced and pinned, not blindly redistributed** (licence + provenance recorded in `registry/skills.md`).
- Do not replace functioning systems without demonstrated advantage. Do not create documentation without functioning code alongside it. Do not invent completion percentages — report validated functionality only (kickoff §16).

## 11. Acceptance tests (kickoff §6.7, Stage 11)
Two mandatory tests before any role transition: **(a) fresh-agent environment restoration** and **(b) fresh-agent new-video production.** Both run per `ONBOARDING.md` checklists with the user observing. The second test is the supreme criterion: produce a genuinely new, standard-compliant video with minimal repeated assistance.

## 12. Future permanent structure (approved 2026-12-16 — activates ONLY after initial studio acceptance)
Owner master update 2026-12-16: after initial studio completion + formal owner acceptance, **Arena → Animation Lab Lead / Studio R&D Lead** (permanent animation technology), **Claude 1 → Animation Engineering & Lab Maintenance**, **Claude 2 → Animation Research & Development**, and a **separate YouTube Production Agent** (new conversation) runs YouTube production from tagged stable releases only. Owner retains creative direction, final release/video approval and publishing. Until the owner authorizes the transition, §1 governs and nothing transfers. Canonical: `docs/FUTURE-ORGANISATIONAL-TRANSITION.md` · gates `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md` · Lab charter `docs/ANIMATION-LAB-CHARTER.md` · releases `docs/RELEASE-MANAGEMENT.md` (VERSION pre-1.0.0 — no releases yet).
