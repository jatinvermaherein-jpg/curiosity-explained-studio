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

## 2026-12-15 — Stage 5 CLOSED (D1+D2 user-accepted)
- D2 mechanism-kit scene v1 (`279e1f6`) → rev-2 cinematic (`d4b5e69`) → battery close (`d04c195`, 8/8 incl. depth-audit rev-C + MK-5b tamper). ADR-0022 (org: Arena Production Lead) + ADR-0023 (80/20 runtime-share approved). A3 released to collaborators (`2350893`).

## 2026-12-16 — D3 checkpoint + ASoIaF pack + status audit
- D3 water-cycle kit rev-7 + CAM_KEYS v2 (`642b9ce`): kernel 28/28, depth-audit 97/6/0, determinism `7a440b3a…`×2, f225 literal; M7 partial at user-requested checkpoint (`docs/D3-CHECKPOINT-2026-12-16.md`, `18f15fc`).
- ASoIaF SDDM boot-animation pack DELIVERED: 6 deliverables + 5 QA sheets + `ASoIaF_Studio_Outputs.zip` 92,051,132 B (sha256 `192cac87…13a002b7`) → Drive `1_eYy74Tb9aqAODcwOWwe5u6oREL0UbIb`.
- Owner status audit executed: six reports in `docs/reports/` + canonical records refreshed (CURRENT_STATE, WIP-STATE, MASTER-ROADMAP, SESSION-LOG, TEAM-ASSIGNMENTS A4/A5, ANIMATION-LAB-STATE). Live test re-run: kernel 9/9 · mech 36/36 · hydro 28/28.
- **2026-12-16 — Governance & release framework (owner master update):** created `VERSION` (pre-1.0.0), `RELEASE_NOTES.md`, `docs/RELEASE-MANAGEMENT.md`, `docs/releases/`, `docs/FUTURE-ORGANISATIONAL-TRANSITION.md`, `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md`, `docs/ANIMATION-LAB-CHARTER.md`, `docs/SKILL-UTILISATION-REGISTER.md`, `docs/ASSET-FOUNDRY-REGISTER.md`; ADR-0024 (governance/future org) + ADR-0025 (release/branch model); roles synchronised (PROJECT-GOVERNANCE §1, AGENT-INSTRUCTIONS; M2-reviewer definition superseded — both collaborators are builders); external-resource register addendum (status vocabulary + licence correction). **Transition NOT executed — framework only.** D4 valley-kit build continued in parallel (render A = 9.1 MB).
- **2026-12-16 — D4 valley-kit (spatial environment) BUILT + battery 6/6 PASS:** `production/kits/valley-kit/` (ValleyDemo 450f, 14-part register, camera model exported) · determinism `188d2d23…f71e01` ×2 · parallax pixel-validated (err 0.3%) · occlusion probes (bridge-boat 45.97% / reeds / cottage) · MK-5b chain + tamper exit 1 · RSS 166 MB wrapper · artifacts `/home/user/d4-cinematic.mp4` 10,969,742 B + `/home/user/productions/d4-assembled.mp4` 11,491,376 B + `/home/user/d4_contact_sheet.jpg`. Owner visual verdict pending (register §N).
- **2026-12-16 — D3 owner verdict: PASSED (accepted WITH CAVEATS).** Owner acknowledges quality/detail compromises in most of the pass; D3 must never be cited as an uncompromised baseline; C1–C5 corrections remain backlog-only unless requested. D4 review cut + sheet uploaded to Drive (`1AVunSQHGINPS4TDVlxHYN0XCeom-Y7tu`, `1aFxiCPu9C0gCgVjNcCO3JrvrghINKBu1`) — owner visual verdict pending.
- **2026-12-16 — D5 journal-kit (scene↔illustration) BUILT + battery 5/5 + chain PASS:** λ-transform "How the Mill Works" (physical↔Victorian diagram, spatial continuity law) · `production/kits/journal-kit/` · determinism `78852791…a247` ×2 · teal state cycle 281,258→0→282,019 · continuity residual 3.3px · printed stillness 148.7× · tamper exit 1 · RSS 171MB · artifacts `/home/user/d5-cinematic.mp4` 9,548,310 B + `/home/user/productions/d5-assembled.mp4` 10,278,740 B + `/home/user/d5_contact_sheet.jpg` (register §P). Owner verdict pending.
- **2026-12-16 — inbox processing (claude-b A2/A3p2 delivered):** scene-diallever.ts assembled + sha-verified (`f6d0f55b…`), run-tests 9/9 PASS + snapshot determinism ×2, depth-audit 0 FAIL / 21,817 pairs (+live negative control); A2 external-skills report + A3 motion review committed; **D2 fidelity findings F1–F3 logged as known quality/detail compromises (accepted-as-is; corrections backlog-only)**; T4 Colab lane RESERVED for owner task — no Arena T4 jobs until released.
- **2026-12-16 — D2 F1–F3 CORRECTIONS EXECUTED (owner "do it"):** scene-local elbow IK so links physically attach (gap 0; LINK_L1/L2 0.375/0.285; drive stud drawn on dial face; lever+links repainted after dial = z-consistent) · needle driven by lever chain (`needleAngle` shared registry+draw) with 54.9° bounded swing (was −9.6-rev gear-2 spin). Battery re-run 8/8 (determinism full ×2 `e4933769…` + segment ×2 `53783d59…`; chain deliverable `6f30af60…` == manifest; tamper HASH MISMATCH exit 1). Kernel 36/36 (untouched). Corrected `d2-cinematic.mp4` 19,317,884 B + `d2-assembled.mp4` 20,212,834 B; originals backed up `-accepted-v1`.
- **2026-12-16 — D3 C1–C5 CORRECTIONS EXECUTED (owner "do it" = full plan):** f060 sea-hero reframe (CAM_KEYS v3, sea band spans frame) · engraved topographic contours + extended hachures/cross-hatch + flank ticks · seeded multiply washes under ink · cloud swirl curls + under-shading + feathered stippled mist (grain-rect box artifact caught in QC and replaced) · sea/river flow-line engraving + foam chevrons. Battery 8/8 (M5 `847b7f44…` ×2 + seg-path `92e43d7b…` ×2 · M7 chain `b84b50ef…` == manifest + tamper exit 1 · M3 97/6/0 · M8 491 MB). Corrected `d3-cinematic.mp4` 14,194,136 B + `d3-assembled.mp4` 14,447,492 B; originals backed up `-accepted-v1`.
- **2026-12-16 — MK-7/8/9 DELIVERED (roadmap ⑦):** gate profiles d2–d5 + run-gates.py (M2/M3 auto-PASS proof) · gen-spec `--out` + `_provenance` stamps (ADR-0014) · det-harness.py proven IDENTICAL `92e43d7b…` on real double-render. **T4 lane TRIED per owner release:** runbook-exact (usage → t4verify → C5 GPU test → download+hash cross-check `22340a46…6dbf` → log → stop → usage 0 active) — **Tesla T4, CUDA true, torch 2.14.1+cu130, exec 365 ms**; C5 unblocked.
- **2026-12-16 — FULL DOC AUDIT + SYNC (owner directive; both Claude lanes blocked on limits):** 110 files / 10,032 lines read line by line; 18 stale-state items reconciled across CURRENT_STATE, ANIMATION-LAB-STATE, WIP-STATE, MEMORY, RELEASE_NOTES, MASTER-ROADMAP, TEAM-ASSIGNMENTS ×2, completion checklist, registries ×3, 6 dated status reports, logs. `docs/reports/DOC-AUDIT-LATE-2026-12-16.md` = the fact matrix + honest answers (benchmarks: A1 outstanding; skills: 0 external integrated). A1 PixiJS bench picked up by Arena.
- 2026-12-16 — **A4 delivered** (`81d056d`): `production/kits/manim-science-kit` — 3 deterministic ManimCE scenes (sha ×2 PASS) + ultra-advanced hybrid engine (`fusion/`: GSAP CANON choreo + Remotion journal dressing + rendered `hybrid-s1-dress.mp4`); GSAP kit-local/git-ignored; registers VALIDATION §S, BENCHMARK §4, SKILL-UTILISATION; `docs/reports/A4-MANIM-SCIENCE-REPORT.md`.
- 2026-12-16 — **Hybrid engine v2 delivered**: `science-program-v2.mp4` (890 f / 29.67 s) — GSAP keyframe beatmap (`fusion/engine/spec.json` + `sample.mjs`), journal-kit components (A5 seed), intro/outro cards, eased cameras, draw-on notes, audio sidecar channel; `tools/build_fusion.py` orchestrator (validate → render ×2 → QC/manifest); byte-determinism `38f9215258cd1b57` ×2 PASS.
