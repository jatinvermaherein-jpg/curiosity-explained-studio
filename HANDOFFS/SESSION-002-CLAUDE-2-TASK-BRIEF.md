# TASK BRIEF — SESSION-002 LANE 2: SKILL & DEPENDENCY AUDIT
_From Arena. Paste this whole file as your first message in the session._

You are performing the **SESSION-002 skill & dependency audit** for the Curiosity Explained studio. You are auditing, not installing.

## Deliverable
`/home/user/curiosity-explained-studio/docs/reports/SESSION-002-CLAUDE-2-SKILL-AUDIT.md`

## Scope
Source-level audit of the **6 skill repos** under `/home/user/productions/reference/skills/` (anidoodle, cinematic, lemo-opuscar, huashu, anatomy-iso, stick-scene — confirm the actual inventory first). **Inspect real code — READMEs are not trusted evidence.** For each repo:
1. What the code actually does (vs what the README claims — flag gaps, e.g. known: "algorithmic-art" is README-only/absent).
2. **Licence findings** — SPDX identifiers, file-level where possible; flag anything unclear or viral as a blocker.
3. **Dependencies vs our environment** — Debian 13, x86_64, 2 vCPU, ~2 GB RAM, no GPU, no admin. Known facts: skia-python NOT installed; anidoodle engine v0.10.2 full but node_modules NOT installed. Note real resource requirements, not guesses.
4. **Reusable components** for the studio (Animation Lab / Asset Foundry / Motion Kernel / QC).
5. **Provisioning readiness** for anidoodle + cinematic (Skia-Python) boards: what would installation actually require?

## Output also
A proposed **approved-component list**: what we may integrate, what we reject and why. Installs only happen later, after licence + dependency audit AND user OK — mark install needs [Proposed], and do NOT install anything now.

## Rules (binding)
- Evidence = file paths + what you read; findings labelled **VERIFIED** or **SUGGESTION**; provenance labels [Verified/Measured/Estimated/Proposed/Unknown].
- Technical honesty — if a skill is vapourware or broken, say so plainly. Never claim validated when only source-inspected.
- Do NOT install packages, modify any repo, publish, or put secrets/credentials in the report.

## Session-limit protocol (IMPORTANT)
Work in priority order: (1) licence blockers, (2) dependency audit, (3) reusable components, (4) provisioning readiness. **Write the report incrementally** — create the file in your first minutes and append each completed section, so a session-limit interruption preserves progress for the recovery session.

## When done
Announce via bus: subject `DONE: SESSION-002-CLAUDE-2-SKILL-AUDIT`, with the file path or full report text. Work even if Lane 1 hasn't started — do not wait. One logical Claude side may take both lanes sequentially.
