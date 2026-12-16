# CURRENT STUDIO STATUS — 2026-12-16 (evidence-backed live audit)

_Audit commands executed this date in the live environment. Labels: IMPLEMENTED · TESTED · PRODUCTION-VALIDATED · PARTIALLY IMPLEMENTED · DOCUMENTED ONLY · PLANNED · BLOCKED · REJECTED. No completion percentages without evidence._

> **Note on the directive's checklist:** parts of the owner questionnaire predate the latest acceptance events. D2 is **complete and user-accepted** (2026-12-15, register §L); the active demo is **D3 Water Cycle** (checkpointed mid-build, register §M); an additional ASoIaF SDDM pack was completed and delivered 2026-12-16. This report states actual position.

## 1. Repository & sync [Measured today]
| Item | State |
|---|---|
| Branch / HEAD | `main` / **`18f15fc`** ("chore(d3): untrack water-cycle-kit node_modules symlink + gitignore") |
| GitHub sync | pushed clean to `jatinvermaherein-jpg/curiosity-explained-studio` (deploy key active) |
| Working tree | **clean** — zero uncommitted changes at audit time |
| Recent commits | `642b9ce` D3 checkpoint · `9403a44` ADR-0023 + D3 spec · `2350893` Stage 5 closed + A3 release · `d04c195` D2 battery 8/8 · `d4b5e69` D2 rev-2 cinematic · `279e1f6` D2 scene v1 |
| Frozen baseline | tag `session-002-baseline` → `91f2759` (history untouchable) |

## 2. Sessions & roadmap
- **Session-002:** CLOSED, user-accepted 2026-12-14 (migration validation + independent reviews reconciled).
- **Session-003:** OPEN. MK-1..MK-6 gates PASS (register §J). Stage 5 (D1+D2) **CLOSED 2026-12-15**. Stage 6 (D3+D4+D5) **IN PROGRESS** — D3 mid-build at user checkpoint.
- Workspace ASoIaF boot-animation pack (out-of-repo brief): **COMPLETE + delivered** 2026-12-16 (6 deliverables + QA sheets + `ASoIaF_Studio_Outputs.zip` → Drive `1_eYy74Tb9aqAODcwOWwe5u6oREL0UbIb`).

## 3. Capability classifications
| Capability | Class | Evidence |
|---|---|---|
| Monorepo, governance, memory architecture, registries | PRODUCTION-VALIDATED | operating since kickoff; records updated today |
| Motion Kernel P1–P6 (ADR-0016) | PRODUCTION-VALIDATED | `kernel.test.mjs` **9/9 re-run today**; used in accepted D1 |
| Motion Kernel v2 mechanical fns (ADR-0021: gearAngle, gearTeeth, crankSliderPos, linkAngle, dialNeedle) | PRODUCTION-VALIDATED | `mech-kernel.test.mjs` **36/36 re-run today**; used in accepted D2 |
| hydro-kernel (D3 class: particles/fluids approximations) | TESTED | `hydro-kernel.test.mjs` **28/28 re-run today** (tsc strict); D3 not yet user-accepted |
| D1 Antique Book demo | PRODUCTION-VALIDATED | battery v3 8/8, user "pass" ×3, register §K–K.2, `d1-assembled.mp4` 53,903,026 B |
| D2 Mechanical System demo | PRODUCTION-VALIDATED | battery 8/8, user "pass", register §L, `d2-cinematic.mp4` 19,054,135 B + `d2-assembled.mp4` 16,914,736 B |
| D3 Water Cycle demo | PARTIALLY IMPLEMENTED | register §M: M1–M6 PASS (determinism `7a440b3a…`×2; `d3-cinematic.mp4` 12,192,859 B); M7 PARTIAL (seg-150-300 SUSPECT → re-rendering now); M8/M9 pending |
| MK-5b sidecar→assemble→audio-verify chain | PRODUCTION-VALIDATED | D1 + D2 assembled outputs; tamper = loud `HASH MISMATCH` exit 1 |
| MK-7..MK-9 (gate profiles, gen-spec stamps, determinism harness) | PLANNED | not started |
| Remotion 4.0.537 (antique-book-kit) + 4.0.231 (airplane-kit legacy) | PRODUCTION-VALIDATED | divergence preserved per ADR-0017 |
| Reelforge 7.4.0 | PRODUCTION-VALIDATED | Wrinkly reconstruction, frames corr 0.9853, audio byte-identical |
| ManimCE 0.22.1 (MIT) | TESTED (bench) / PARTIALLY IMPLEMENTED (integration) | isolated `/home/user/.manim-tools`; Cairo bench deterministic (`d1349a6a`, mp4 `388e57b7` ×2, 2.2 s/124 MB); no production scene yet → A4 assigned |
| PixiJS Experiment B numeric bench | PLANNED (assigned) | `experiments/` contains `manim-bench` only — no pixi-bench yet; A1 assigned to Claude 1 |
| iArt MIT skill packs ×7 | IMPLEMENTED (installed) / TESTED (discovery) | `.claude/skills/`; discovery verified; not yet used in a production task |
| Official google-colab-cli v0.8.1 (Apache-2.0) | TESTED | C1–C4, C6–C7 PASS; T4 verified ×4; artifact sha `ee57e9e9…` identical VM+local+×3 |
| Colab GPU operation (C5) | BLOCKED (owner decision) | script `tests/colab/c5_gpu_test.py` ready; SKIPPED by user order 2026-12-15 |
| colab-mcp (official) | DOCUMENTED ONLY (fallback C8) | CLI primary works; MCP = fallback if CLI path ever breaks |
| HF ZeroGPU lane | PARTIALLY IMPLEMENTED | app `infrastructure/hf/zero-gpu-space/`; Space `idk-who-iam/curiosity-motion-studio` registered PRIVATE; **nothing deployed** (user token decision pending) |
| Docker portability scaffold | PARTIALLY IMPLEMENTED (dormant) | `infrastructure/portable/` complete by audit; never built/run (HF cpu-basic = paid-only, ADR-0020 excludes) |
| Google Drive connector (44 tools) | PRODUCTION-VALIDATED | daily use; recovery layer; memory snapshots |
| Railway MCP bridge (bus + YT tools) | PRODUCTION-VALIDATED | live; **untouchable**; 30 messages served |
| Bridge-secret rotation | BLOCKED (owner decision) | incident `SECURITY-INCIDENT-2026-12-14.md`; runbook ready; never claim rotated |
| Google Colab direct execution path (Arena→Colab) | TESTED | see `COLAB-DIRECT-INTEGRATION-STATUS.md` |
| Cloudflare Workers Free | DOCUMENTED ONLY | not surveyed; no demonstrated need — do not add infrastructure |
| wstcpyt/manim-mcp, paulnegz/manim-mcp | REJECTED | insecure / ManimGL |
| news-documentary-video-skill, video-talkcraft | REJECTED | BY-NC-SA / PolyForm NC (non-commercial) |
| remotion-dev/skills | REJECTED for install (REFERENCE only) | public repo ≠ licensed; no LICENSE file found |

## 4. Live test evidence (re-run 2026-12-16)
- `kernel.test.mjs` → **9 pass, 0 fail** · `mech-kernel.test.mjs` → **36 passed, 0 failed** · `hydro-kernel.test.mjs` → **28/28 PASS** (tsc --strict clean).
- Lesson re-confirmed: `/tmp` build dirs (`/tmp/kbuild`, `/tmp/mkbuild`, `/tmp/hydrobuild`) are wiped on sandbox restart — recompile recipe is part of each suite's run book.

## 5. Environment pins
Node v20.20.2 · Python 3.13.18 · Pillow 13.0.0 · numpy 2.3.5 · ffmpeg n9.0.2 (`/home/user/bin/ffmpeg`; no ffprobe, no `-vsync`) · ManimCE 0.22.1 · google-colab-cli 0.8.1 (pinned + shim `infrastructure/colab/colab-shim.sh`) · Remotion 4.0.537 / 4.0.231. Legacy python needs `PYTHONPATH=/home/user/.pydeps` + `PATH=/home/user/bin`.

## 6. Blockers (top)
1. **SEC-1** bridge-secret rotation — owner schedules the 30 s FLIP (runbook ready).
2. **D3 M7–M9** — in execution now (seg re-render → assemble → RSS → sheet → owner review).
3. **Collaborator lanes at usage limits** (owner-confirmed 2026-12-16) — A1/A3/A4/A5 queued on bus + outbox; Arena continues solo meanwhile.
4. **HF Space deploy** — awaiting user HF token/credentials decision (never assume).

---
> **DATED SNAPSHOT — superseded in parts (2026-12-16 late doc audit).** Later same-day events: D3/D4/D5 built + batteried (D3 PASSED w/ quality-compromise caveat; D2 F1–F3 + D3 C1–C5 corrections executed) · MK-7/8/9 delivered · **C5 GPU TESTED PASS on Tesla T4** (owner released the lane; the "C5 skipped/owner-gated" lines above are historical) · ADR-0023 amendment: operative runtime-share = **50/50**, 80/20 = future option only. Live state: `CURRENT_STATE.md` + `docs/VALIDATION-REGISTER.md` + `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.
