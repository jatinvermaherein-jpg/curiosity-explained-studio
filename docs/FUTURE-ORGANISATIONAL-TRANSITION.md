# FUTURE ORGANISATIONAL TRANSITION — plan (NOT YET EXECUTED)

_Authorized as a framework by owner master governance update 2026-12-16. This document PREPARES the transition. The transition itself triggers ONLY by explicit owner authorization AFTER the initial studio acceptance gates pass. Until then: Arena remains Studio Builder & Development Lead; no Production Agent is created; no responsibilities transfer._

## 1. The two phases

| Phase | Who does what |
|---|---|
| **NOW → initial completion** (unchanged) | Arena = overall Studio Builder & Development Lead, accountable for technical integration & completion; Claude 1 = animation/motion implementation; Claude 2 = animation R&D & implementation; Arena assigns work to both; owner governs. **Do not interrupt D2/D3/D4/D5, Colab, ManimCE or remaining engineering work.** |
| **AFTER owner acceptance** (this plan) | Arena → Animation Lab Lead / Studio R&D Lead · Claude 1 → Animation Engineering & Lab Maintenance · Claude 2 → Animation Research & Development · NEW separate YouTube Production Agent (new conversation) operates production from stable releases only. |

## 2. Definition of initial studio completion

Documentation or repository structure being ready is NOT completion. Gates (full operational checklist in `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md`):

**A. Animation & engine:** D1–D5 demonstrated & accepted · Motion Kernel validated across animation categories · unified 2D/2.5D architecture operational · ManimCE in actual production workflow · PixiJS evaluated + adoption decision documented · reusable component library established · Asset Foundry + image-generation workflow operational · animation QC & visual-regression system operational · deterministic rendering & assembly validated · MK-7–9 completed or explicitly owner-accepted as deferred.

**B. Production pipeline:** research/claim-sheet · script/VO · asset planning & generation · animation & rendering · caption/audio/QC · thumbnail & archive workflows — all operational/validated. Publishing stays owner-controlled.

**C. Infrastructure:** direct Arena→Colab integration validated under eligible free-tier rules · stable environment protected · storage/backup tested · dependencies pinned · portability & restoration documented · security incidents & credentials properly handled · no paid infrastructure required.

**D. Agent restoration & production test (MANDATORY RELEASE GATE):** after the studio is stable enough, a fresh Production Agent in a separate conversation must: receive production instructions → access the released studio → understand the workflow → discover approved skills/tools → restore the environment → **produce a completely new Short** → pass production QC → archive the deliverable → operate **without relying on Arena's experimental workspace**. The test must be genuine — Arena must NOT secretly perform the production work.

**E. Final gate:** owner formally accepts the initial studio release, then authorizes the organisational transition.

## 3. How the Production Agent is created & provisioned (post-gate)

1. Owner opens a NEW conversation and creates the Production Agent (Arena does not self-spawn it).
2. It receives: `ONBOARDING.md` → `PROJECT-GOVERNANCE.md` → `AGENT-INSTRUCTIONS.md` → `PRODUCTION-STATE.md` → `docs/WORKFLOWS.md` (production workflow v2) → the released studio checkout at the **latest stable tag**.
3. Skills/tools provisioned from `registry/skills.md` + `docs/SKILL-UTILISATION-REGISTER.md` (approved & relevant only) + `registry/dependencies/` (Production tier).
4. Its studio version is selected as the newest `vX.Y.Z` tag on `main`; it never checks out `animation-lab` or `lab/*`.
5. It operates the production pipeline (topic → research → claim sheet → script → VO prep → visual planning → assets → animation → assembly → captions/audio/QC → thumbnail → archive) with **owner final approval + publishing**.

## 4. How Arena becomes Animation Lab Lead

On owner authorization: Arena's charter changes from "build the studio" to `docs/ANIMATION-LAB-CHARTER.md` (permanent): maintain stable architecture · direct Lab research · assign Claude work · discover/evaluate external tools · maintain experimental branch · build reusable capabilities · manage checkpoints & release candidates · integrate validated improvements · maintain docs/dependencies/benchmarks · coordinate future versions. Arena stops being the routine final YouTube producer.

## 5. Permanent collaborator assignments (post-transition)

- **Claude 1 — Animation Engineering & Lab Maintenance:** Motion Kernel maintenance · engine architecture · reusable motion components · performance · compatibility · regression tests · determinism · stabilisation & release prep · integration of new animation systems.
- **Claude 2 — Animation Research & Development:** new techniques · external skills/libraries · effects & visual systems · 2D/2.5D components · prototypes · image-generation research · Asset Foundry · benchmarks.
- Both remain active builders, never idle reviewers (standing owner law). Arena manages assignments and owns the integrated result.

## 6. Production requests → Lab tasks → releases

Production Agent's needs flow BACK as development requests → Arena prioritises into Lab assignments → Claude 1/2 implement → benchmarks/tests/visual QA → Lab checkpoint → release candidate → stabilisation → owner approval where required → merge to `main` + patch tag → Production Agent upgrades to the new tag. The Lab never silently alters production; the Production Agent never depends on experimental code.

## 7. Rollback if a release breaks production

Production reverts to the previous tag immediately (tags immutable). Arena opens a `hotfix/*` or Lab fix task; patch release follows; `docs/releases/vX.Y.Z.md` names the rollback target.

## 8. Handoff packages (prepare now, deliver at transition)

- **Initial studio completion handoff:** this doc + `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md` (evidence-filled) + `docs/reports/` final status + VALIDATION-REGISTER full state.
- **Future Animation Lab handoff:** `docs/ANIMATION-LAB-CHARTER.md` + registers (external resource / skill utilisation / asset foundry) + benchmark baselines.
- **Future Production Agent onboarding:** `ONBOARDING.md` (extend Phase A with release-tag checkout step at transition) + `PRODUCTION-STATE.md` + `docs/WORKFLOWS.md` + stable-tag archive instructions.

## 9. Trigger

Only explicit owner authorization, after gates A–D evidence is presented and gate E (formal acceptance) occurs. Before that moment this file is a PREPARATION document and nothing in it transfers authority.
