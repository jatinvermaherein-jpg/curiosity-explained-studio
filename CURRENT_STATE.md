# CURRENT STATE

> **Where we are:** Session-003 OPEN. **Stage 5 (D1+D2) CLOSED, both USER-ACCEPTED.** Stage 6 IN PROGRESS: **D3 Water Cycle mid-build** (register §M; M1–M6 PASS, M7 executing). ASoIaF SDDM boot-animation pack COMPLETE + delivered 2026-12-16. Git `main` **`18f15fc`** pushed clean.
**Authoritative status snapshot. Updated at every substantial milestone.** Last update: **2026-12-16** (live audit — full detail in `docs/reports/CURRENT-STUDIO-STATUS-2026-12-16.md`).

## Phase
**Studio development.** Stages 0–1 CLOSED-in-fact (Stage 1 formally remains open) · Stage 3 CLOSED · **Stage 5 CLOSED 2026-12-15** (D1 Antique Book + D2 Mechanical System, both user-accepted with batteries 8/8) · **Stage 6 IN PROGRESS** (D3 Water Cycle = active build; D4/D5 queued). Direction: **ADR-0018 as amended — operative target 50% 2.5D / 50% 2D runtime-share** (ADR-0023 amendment 2026-12-16: 80/20 = possible future option, NOT a mandatory quota).

## What exists and works right now
| Item | Status | Evidence |
|---|---|---|
| Monorepo + governance + registers | [Verified] | git `18f15fc`, pushed to GitHub |
| Motion Kernel P1–P6 (ADR-0016) | [Verified] PRODUCTION-VALIDATED | `kernel.test.mjs` 9/9 (re-run 12-16) |
| Motion Kernel v2 mechanical fns (ADR-0021) | [Verified] PRODUCTION-VALIDATED | `mech-kernel.test.mjs` 36/36 (re-run 12-16) |
| hydro-kernel (D3) | [Verified] TESTED | 28/28 (re-run 12-16, tsc strict) |
| **D1 Antique Book demo** | [Measured] USER-ACCEPTED ×3 | battery v3 8/8, register §K–K.2, `d1-assembled.mp4` 53,903,026 B |
| **D2 Mechanical System demo** | [Measured] USER-ACCEPTED | battery 8/8, register §L, `d2-cinematic.mp4` 19,054,135 B |
| **D3 Water Cycle (ultra detailed)** | [Measured] IN PROGRESS | register §M M1–M6; `d3-cinematic.mp4` 12,192,859 B; determinism `7a440b3a…`×2 |
| **ASoIaF SDDM boot pack** (6 deliverables + QA) | [Measured] DELIVERED | `ASoIaF_Studio_Outputs.zip` 92,051,132 B → Drive `1_eYy74Tb9aqAODcwOWwe5u6oREL0UbIb` |
| MK-5b integration chain | [Measured] PRODUCTION-VALIDATED | D1+D2 assembled outputs, tamper loud-reject |
| ManimCE 0.22.1 Cairo bench | [Measured] deterministic | `experiments/manim-bench/` (`d1349a6a` / `388e57b7` ×2) |
| Colab direct CLI path (official google-colab-cli 0.8.1) | [Measured] TESTED | C1–C4/C6/C7, T4 ×4, sha `ee57e9e9…` identical ×3 |
| iArt MIT skills ×7 installed | [Verified] discovery | `.claude/skills/` |
| Google Drive connector + Railway MCP bridge | [Verified] | daily use; bus serves 30+ messages |
| **Six owner-requested status reports** | [Verified] | `docs/reports/*-STATUS-*.md` + `AGENT-WORK-AND-ASSIGNMENT-REPORT.md` (2026-12-16) |

## What is NOT yet done (honest)
- D3 battery M7–M9 (MK-5b chain re-run, RSS sampler, contact sheet + owner review) — **in execution**.
- PixiJS Experiment B numeric bench — assigned (A1, Claude 1); not started.
- ManimCE production integration — assigned (A4, Claude 1, sequenced after A1).
- MK-7..MK-9 (gate profiles, gen-spec stamps, determinism harness) — planned.
- Colab C5 GPU smoke — **skipped by owner order 2026-12-15**; script ready.
- HF ZeroGPU deploy — awaiting user token decision (Space registered PRIVATE).
- Security: bridge-secret **rotation PENDING owner decision** (runbook ready; never claim rotated).
- D6 caption_metrics.py legacy defect (work order, non-blocking).

## Pending authorizations / user actions
1. Bridge-secret rotation FLIP scheduling (30 s restart window; runbook `docs/SECURITY-INCIDENT-2026-12-14.md`).
2. HF Space token/credentials decision (deploy step).
3. (Optional) C5 GPU smoke on free T4 — currently skipped by your order.

## Next actions (in order)
1. **D3 completion:** M7 MK-5b chain → M8 RSS → M9 sheet → owner review ("ultra detailed" bar).
2. MK-7..MK-9 interleave; then D4 (spatial environment) + D5 (scene→illustration) slate.
3. Collaborator lanes (queued behind usage limits): A1 PixiJS bench → A4 ManimCE kit (Claude 1); A2 wrap → A3-2 → A5 components (Claude 2).
4. Fresh-agent restoration + independent-video test (Stage 11) after Stage 8.

## Environment notes (current sandbox)
2 vCPU / ~2 GB RAM / no GPU / Debian 13 / Python 3.13.18 / Node v20.20.2 / Remotion 4.0.537 (kits) + 4.0.231 (legacy) / ffmpeg n9.0.2 via `/home/user/bin` (no ffprobe, no -vsync) / ManimCE 0.22.1 `/home/user/.manim-tools` / google-colab-cli 0.8.1 `/home/user/.colab-tools`. `/tmp` wipes on restart: recompile kernel builds (`/tmp/kbuild`, `/tmp/mkbuild`, `/tmp/hydrobuild`) before test suites. Legacy python: `PYTHONPATH=/home/user/.pydeps` + `PATH=/home/user/bin`.
- **2026-12-16 governance update (owner master directive):** future organisational framework + release system (pre-1.0.0) + registers established (ADR-0024/0025; `docs/FUTURE-ORGANISATIONAL-TRANSITION.md`, `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md`, `docs/ANIMATION-LAB-CHARTER.md`, `docs/RELEASE-MANAGEMENT.md`). **Transition NOT executed** — Arena remains Studio Builder until owner acceptance; both Claude collaborators remain builders. D4 valley-kit in active build (render A done, B running) — development never paused.
