# CURRENT STATE

> ⚠️ **SNAPSHOT-LAG NOTICE (2026-12-20, sync pass):** sections below that stop at 2026-12-16 are
> HISTORICAL SNAPSHOTS. Corrections since: **A1 PixiJS CLOSED** (ADR-0026 DEFER) · **D1–D5 ALL
> owner-accepted** ("all gate of mine passed", 2026-12-16 — D3 keeps its quality caveat) ·
> **demo battery 7/7 COMPLETE** + Drive-delivered (πr²/WW1/MRI/bombs/birds/spray/LPG, §AG–§AP) ·
> **⑨ unified engine v1** (§AR) · **Step 0b PASS** (§AS) · **Visual direction ACCEPTED**
> (`docs/VISUAL-DIRECTION.md`) · git `main` = `95ee971c`+. Live truth: `WIP-STATE.md` + `MEMORY.md`
> + `docs/VALIDATION-REGISTER.md` + `docs/GROUND-TRUTH-CAPABILITY-AUDIT-2026-12-20.md`.

> **Where we are:** Session-003 OPEN. **ALL OWNER GATES PASSED 2026-12-16 ("all gate of mine passed"):** D1 ✓ · D2 ✓ (+F1–F3 corrected, §L3) · D3 ✓ PASSED **WITH quality/detail compromises — standing caveat on every reference** (+C1–C5 corrected, §M3) · D4 ✓ (§N/N9) · D5 ✓ (§P/P8). **Stage 6 CLOSED → Stage 7 ENGINEERING STARTED** (owner: "start engineering") — A1 PixiJS bench first → kit exports + pipelines + regression baselines → unified engine → first Short. MK-7/8/9 DELIVERED · Colab runbook DONE + C5 GPU tested on Tesla T4. **SEC-1 rotation = owner-scheduled at full project stability** (OUTSTANDING; never claim rotated). Git `main` **`e25210a`** pushed. (Doc audit `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.)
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
| **D3 Water Cycle (ultra detailed)** | [Measured] **PASSED (accepted WITH quality/detail compromises 2026-12-16 — NEVER cite as uncompromised baseline)** | register §M/§M2: battery 8/8 (corrected C1–C5 version: `d3-cinematic.mp4` 14,194,136 B, determinism `847b7f44…`×2; original backed up `-accepted-v1`) |
| **D4 Valley Traverse (spatial)** | [Measured] BUILT + battery 6/6 — **owner N9 verdict PENDING** | register §N; Drive `1AVunSQHGINPS4TDVlxHYN0XCeom-Y7tu` |
| **D5 Journal Kit (scene↔illustration)** | [Measured] BUILT + battery 5/5 + chain — **owner P8 verdict PENDING** | register §P; Drive `11wR3WN-jyo-ofPAzKLP0v0SGGNiCY85j` |
| **MK-7/8/9 (gate profiles · gen-spec stamps · det-harness)** | [Measured] DELIVERED + proven | `production/engine/gate-profiles/`, `run-gates.py`, `det-harness.py` (register §J2) |
| **Colab T4 GPU op (C5)** | [Measured] **TESTED PASS 2026-12-16** (owner released lane) | Tesla T4, CUDA true, torch 2.14.1+cu130, exec 365 ms; artifact `22340a46…6dbf` |
| **ASoIaF SDDM boot pack** (6 deliverables + QA) | [Measured] DELIVERED | `ASoIaF_Studio_Outputs.zip` 92,051,132 B → Drive `1_eYy74Tb9aqAODcwOWwe5u6oREL0UbIb` |
| MK-5b integration chain | [Measured] PRODUCTION-VALIDATED | D1+D2 assembled outputs, tamper loud-reject |
| ManimCE 0.22.1 Cairo bench | [Measured] deterministic | `experiments/manim-bench/` (`d1349a6a` / `388e57b7` ×2) |
| Colab direct CLI path (official google-colab-cli 0.8.1) | [Measured] TESTED | C1–C4/C6/C7, T4 ×4, sha `ee57e9e9…` identical ×3 |
| iArt MIT skills ×7 installed | [Verified] discovery | `.claude/skills/` |
| Google Drive connector + Railway MCP bridge | [Verified] | daily use; bus serves 30+ messages |
| **Six owner-requested status reports** | [Verified] | `docs/reports/*-STATUS-*.md` + `AGENT-WORK-AND-ASSIGNMENT-REPORT.md` (2026-12-16) |

## What is NOT yet done (honest — audited 2026-12-16 late)
- **Owner verdicts ×4:** D4 N9 · D5 P8 · corrected-D2 · corrected-D3. [CLOSED 2026-12-16 — "all gate of mine passed"]
- **A1 PixiJS Experiment B numeric bench — NOT STARTED. The only un-run benchmark in the plan.** (Owner reallocated A1 to Claude 2; BOTH collaborator lanes now blocked on usage limits → **Arena picks it up**.)
- A3-1 `scene-gearcrank.ts` (Claude 1) — not delivered; blocks the A3 motion-review close.
- A4 manim-science-kit (Claude 1) — assigned, blocked on lane limits.
- A5 component library (Claude 2) — assigned, blocked on lane limits.
- Roadmap ⑧ integration → ⑨ unified engine → ⑩ first Short (after ④⑤⑥).
- Colab **E1** real GPU asset batch (lane now free — next real GPU job) · **E2** ZeroGPU quota behaviour (blocked on owner HF token).
- HF ZeroGPU deploy — awaiting user token decision (Space registered PRIVATE).
- Security: bridge-secret **rotation PENDING owner decision** (runbook ready; never claim rotated).
- Storage/backup **restore drill** evidence · fresh-agent restore doc · fresh-agent release gate (mandatory, owner-run).
- D6 caption_metrics.py legacy defect (work order, non-blocking).

## Pending authorizations / user actions
1. Bridge-secret rotation FLIP scheduling (30 s restart window; runbook `docs/SECURITY-INCIDENT-2026-12-14.md`).
2. HF Space token/credentials decision (deploy step).
3. Verdicts: D4 N9 · D5 P8 · corrected D2 · corrected D3. [CLOSED 2026-12-16 — "all gate of mine passed"] (C5 GPU smoke DONE 2026-12-16 on your release.)

## Next actions (in order)
1. **A1 PixiJS numeric bench (Arena, picked up — lanes blocked)** → its adopt/defer verdict (ADR entry).
2. Colab E1 GPU asset batch on the free T4 lane · then A4/A5 when lanes resume (or Arena continues solo per owner practice).
3. ⑧ integration → ⑨ unified engine → ⑩ first Short; fresh-agent release gate at completion.
4. Fresh-agent restoration + independent-video test (Stage 11) after Stage 8.

## Environment notes (current sandbox)
2 vCPU / ~2 GB RAM / no GPU / Debian 13 / Python 3.13.18 / Node v20.20.2 / Remotion 4.0.537 (kits) + 4.0.231 (legacy) / ffmpeg n9.0.2 via `/home/user/bin` (no ffprobe, no -vsync) / ManimCE 0.22.1 `/home/user/.manim-tools` / google-colab-cli 0.8.1 `/home/user/.colab-tools`. `/tmp` wipes on restart: recompile kernel builds (`/tmp/kbuild`, `/tmp/mkbuild`, `/tmp/hydrobuild`) before test suites. Legacy python: `PYTHONPATH=/home/user/.pydeps` + `PATH=/home/user/bin`.
- **2026-12-16 governance update (owner master directive):** future organisational framework + release system (pre-1.0.0) + registers established (ADR-0024/0025; `docs/FUTURE-ORGANISATIONAL-TRANSITION.md`, `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md`, `docs/ANIMATION-LAB-CHARTER.md`, `docs/RELEASE-MANAGEMENT.md`). **Transition NOT executed** — Arena remains Studio Builder until owner acceptance; both Claude collaborators remain builders. D4 valley-kit in active build (render A done, B running) — development never paused.

## STATE SYNC 2026-12-20 (docs sweep close; append-only)
Full docs sweep complete (`docs/DOCS-SWEEP-2026-12-20.md`, ~130 files read end-to-end). Live deltas since the entries above: D1–D5 all owner-accepted (D3 carries the standing quality/detail-compromise caveat) · studio-look Steps 0–4 + Step 2b type-layers closed · **demo battery RUNNING (owner "go" queue): πr² `4ec05da` ✓ · WW1 `932ee47` ✓ (both GRADED + det ×2 + QC 6/6 + Drive-delivered in folder `curiosity-explained-demos`) · MRI = next** · Q5b materials streamed to claude-b (8/8 parts) · SEC-1 FLIP deferred to full-stability per owner · ADR-0026 PixiJS DEFER · ADR-0028 rod fix CLOSED. Canonical live board = `WIP-STATE.md`; validation evidence = `docs/VALIDATION-REGISTER.md` §AG/§AH/§AI/§AJ.
