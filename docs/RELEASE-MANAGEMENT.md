# RELEASE MANAGEMENT — Curiosity Explained Studio (permanent)

_Authorized by owner master governance update 2026-12-16 §5. Canonical source for branch/version/release procedure. Governs `VERSION`, `CHANGELOG.md`, `RELEASE_NOTES.md`, `docs/releases/`._

## 1. Branch structure (permanent)

| Branch | Purpose | Used by |
|---|---|---|
| `main` | Stable studio — only stabilised, tested, owner-approved code | Production Agent (tagged releases only, post-transition) |
| `animation-lab` | Ongoing Lab development (one per development cycle) | Arena (Lab Lead) + Claude 1 + Claude 2 |
| `lab/*` | Specialised development (e.g. `lab/pixi-deform`, `lab/asset-foundry`) | Lab assignee named in TEAM-ASSIGNMENTS |
| `release/*` | Stabilisation branches before a merge to main | Arena |
| `hotfix/*` | Urgent corrections to stable main | Arena (owner informed) |

**Pre-release interpretation (recorded in DECISIONS.md ADR-0025):** before v1.0.0 there is no stable studio to branch FROM. The initial build therefore continues on `main` as the documented pre-release baseline (every commit is pre-release, tagged `pre-1.0.0` state), and the branch cycle above **activates at v1.0.0**: each accepted merge to main then spawns the next `animation-lab` branch from the new tag. This is an honest-baseline ruling, not a waiver of the structure.

## 2. Development cycle (permanent, post-v1.0.0)

```
STABLE STUDIO (main, tagged)
  → new animation-lab branch from the tag
  → research + skills + assets
  → Arena assigns Claude 1 / Claude 2 tasks
  → implementation and experiments
  → benchmarks + tests + visual QA
  → Lab integration checkpoint
  → release candidate (release/*)
  → stabilisation and regression
  → owner approval where required (visual acceptance = ALWAYS owner)
  → merge into main
  → new studio version + patch number
  → release notes + Git tag
  → next animation-lab branch from the new tag
  → repeat permanently
```

## 3. Version scheme

- `pre-1.0.0` — current: baseline in development (no tags; no invented history).
- `v1.0.0` — initial stable release (only after the completion gates + owner acceptance).
- `v1.0.x` — accepted, stabilised Lab merges (patch increments). A patch is created ONLY after an accepted stabilised merge — **not every experimental commit creates a patch**.
- Minor/major bumps require an owner decision recorded in DECISIONS.md.

## 4. Release documentation requirements

Every release writes: `VERSION` (updated), `CHANGELOG.md` (entry), `RELEASE_NOTES.md` (section), `docs/releases/vX.Y.Z.md` (full notes). Contents: added capabilities · improvements · fixes · changes · security updates · performance comparisons · compatibility · dependencies · known limitations · migration instructions · rollback reference (previous tag = rollback target).

**Lab-vs-release law:** never describe experimental capabilities as released production functionality. Registers (`EXTERNAL-RESOURCE-REGISTER.md`, `SKILL-UTILISATION-REGISTER.md`, `ASSET-FOUNDRY-REGISTER.md`) carry stage labels; a release note may only claim stages actually reached.

## 5. Two-environment governance (Lab ↔ Production)

- **Stable Production Studio:** versioned · tested · reproducible · production-ready · consumed by the separate YouTube Production Agent (post-transition) **from tagged releases only**.
- **Experimental Animation Lab:** new capabilities, skills, visual systems, assets, prototypes, performance experiments, research. Never silently alters the production environment.
- Production discoveries may generate new Lab assignments; Arena prioritises; owner approves major changes.

## 6. Rollback

If a release causes production problems: Production work reverts to the previous tag (releases are immutable; `hotfix/*` from the broken tag); Arena opens a Lab fix task; a new patch release follows. Reference: previous tag named in each `docs/releases/vX.Y.Z.md`.
