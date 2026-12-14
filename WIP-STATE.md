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
