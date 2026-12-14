# TASK BRIEF — SESSION-002 LANE 1: ARCHITECTURE REVIEW
_From Arena. Paste this whole file as your first message in the session._

You are performing the **SESSION-002 architecture review** for the Curiosity Explained studio monorepo at `/home/user/curiosity-explained-studio/`. You are reviewing, not building.

## Deliverable
`/home/user/curiosity-explained-studio/docs/reports/SESSION-002-CLAUDE-1-ARCHITECTURE-REVIEW.md`

## Scope
1. **Studio architecture** — the 3-subsystem design (Studio OS / Production Department / Animation Lab): separation of concerns, interfaces between them, documentation-vs-reality gaps.
2. **Reelforge + Remotion integration** — how the two render engines connect to the pipeline (specs, asset contracts, QC gates), and the risk points of that integration.
3. **Motion Kernel design risks** — the 12-primitive plan vs the D1-minimal-first strategy (cover hinge, page geometry, page deformation, page-turn, camera approach/follow, perspective transform, shadows+occlusion). Where will over-abstraction hurt?
4. **Reproducibility & determinism design** — spec versioning (see VALIDATION-REGISTER D1: regen ≠ shipped spec), byte-determinism evidence (sprite-bake 38/38), asset contracts, rebuild recipes.

## Rules (binding)
- Every finding cites **exact file paths** (line refs where possible).
- Each finding labelled **VERIFIED** (you checked/ran it) or **SUGGESTION** (proposal).
- Provenance labels: [Verified/Measured/Estimated/Proposed/Unknown]. Never claim something is validated when you only read its source.
- Technical honesty — do not soften findings to please anyone.
- Do NOT modify: legacy pipeline files, original productions (`productions/wrinkly-fingers/`, `productions/airplane-remotion-kit/`), locked production/editorial laws. No package installs. No publishing. No secrets/credentials in the report.

## Evidence base (read these first)
- `docs/VALIDATION-REGISTER.md` — Session-002 measurements + discrepancies D1–D9 + incident §E
- `HANDOFFS/2026-12-14-SESSION-002-migration-validation.md` — reconstruction recipe + results
- `BENCHMARK-ARCHIVE/2026-12-14-environment-baseline.{md,json}` — host measurements
- `DECISIONS.md` (ADR-0001..0013), `MASTER-ROADMAP.md`, `docs/DEPARTMENTS.md`, `docs/SOURCE-OF-TRUTH.md`, `registry/`, `infrastructure/compute-manager/STRUCTURE.md`, `FAILURE-ARCHIVE/`

## Session-limit protocol (IMPORTANT)
Write the report **incrementally**: create the file in your first minutes, append each section as it completes. If your session limit hits, the partial report must already be on disk so a recovery session can resume from it. Highest-value findings first.

## When done
Announce via bus: subject `DONE: SESSION-002-CLAUDE-1-ARCHITECTURE-REVIEW`, with the file path (if you share the workspace) or the full report text. Work even if Lane 2 hasn't started — do not wait for the other lane. One logical Claude side may take both lanes sequentially.
