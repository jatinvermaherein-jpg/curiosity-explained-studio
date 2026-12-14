# CHANGELOG
All notable changes to the studio. Keep-a-Changelog style. Versions: repo foundation `0.x`, studio release `1.0` at Stage 12.

## [0.1.0] — 2026-12-14 · KICKOFF
### Added
- Studio monorepo `curiosity-explained-studio` initialized (git, main branch). [Verified]
- Charter (`README.md`), governance (`PROJECT-GOVERNANCE.md`), roadmap (`MASTER-ROADMAP.md` stages 0–13). [Verified]
- Memory architecture: `MEMORY.md` (compact entry), `CURRENT_STATE.md`, `WIP-STATE.md`, `DECISIONS.md` (ADR-0001…0013), `SESSION-LOG.md`, `KNOWLEDGE-INDEX.md`, `PRODUCTION-STATE.md`, `ANIMATION-LAB-STATE.md`, `HANDOFFS/`, `EXPERIMENT-LOGS/`, `BENCHMARK-ARCHIVE/`, `FAILURE-ARCHIVE/`. [Verified]
- `ONBOARDING.md` (fresh-agent path + two acceptance-test checklists), `AGENT-INSTRUCTIONS.md`. [Verified]
- `docs/`: SOURCE-OF-TRUTH, MIGRATION-INVENTORY, DEPARTMENTS (16), WORKFLOWS (production v2 + lab release + checkpoint), EXTERNAL-SERVICES (auth guide). [Verified]
- `registry/`: tools, skills (source-audited), engines, capability manifest, tiered dependency profiles (core/production/animation-lab/selective-3d/remote-compute). [Verified]
- `tools/environment_doctor.py` + `tests/smoke_test.py` (non-destructive). [Measured] run recorded in `BENCHMARK-ARCHIVE/`.
- `labs/animation-lab/`: charter, D1–D5 demonstration specifications (approved slate). [Proposed] demos themselves = Stage 5–6.
- `production/`: owned engine code + kits migrated by copy (originals preserved) — reelforge 7.4, build_check, gen-spec v4.3, sprite/card pipelines, Remotion kit code, doctrine, reports. [Verified] copies; [Untested] until Stage 3 validation.
- `infrastructure/compute-manager/STRUCTURE.md` preserved (conditional Stage 9) incl. secret-flow law.
- FAILURE-ARCHIVE seeded with the 2026-12 known pipeline failure modes. [Verified]

### Decisions
- ADR-0001…0013 recorded (see `DECISIONS.md`), incl. Stage-0 closure: register variants accepted, D1–D5 approved, provisioning authorized post-audit, compute conditional, checkpoint production policy.

### Known issues / open items
- GitHub private remote pending user credential (ADR-0011).
- Migration validation pending (Stage 3).
- Workspace legacy board (`/home/user/WIP-STATE.md`) points here from this milestone.

## 2026-12-14 — Session 002
- Added `docs/VALIDATION-REGISTER.md` (discrepancy + measurement register, incident report).
- `production/kits/airplane-remotion-kit/`: completed runtime companions (src/Root.tsx, src/index.ts, package.json, tsconfig.json, vo-words.json) per register D4; generated assets-manifest.json + frame-ranges.json via spec-tool.
- FAILURE-ARCHIVE: connector-deletion incident, bridge 502, engine hardcoded-path rule.
- ONBOARDING.md: PYTHONPATH=/home/user/.pydeps requirement noted (non-legal edit).
