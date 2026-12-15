# CURRENT STATE

> **Where we are:** Session-002 CLOSED (accepted 2026-12-14). Session-003 OPEN — engineering pre-work MK-1..MK-6 PASS (register §J); **D1 Antique Book Milestone 1 COMPLETE + visual passes 2–3 USER-ACCEPTED** (register §K/K.1/K.2) — assembled demo live. Git pushed to GitHub (`0dcb054`).
**Authoritative status snapshot. Updated at every substantial milestone.** Last update: 2026-12-15 (Motion Kernel v2 36/36 PASS · ManimCE 0.22.1 Cairo bench PASS deterministic · iArt skills 7 installed · Colab C1-C4/C6-C7 PASS [C5 SKIPPED by user] · org ADR-0022 + team assignments live · HF Space registered).

## Phase
**Studio development.** Stages 0–1 CLOSED. Stage 3 (migration validation) CLOSED 2026-12-14. **D1 Antique Book (Stage-5-class deliverable) Milestone 1 delivered** — six ADR-0016 primitives + rendered demo + MK-5b integration (assembled output passing its tests). **Direction (ADR-0018): genuine 2D + 2.5D only, 50/50 runtime-share target.** Next: **D2 mechanism-kit scene build (kernel v2 landed 36/36)** → PixiJS bench (A1) + skills verification (A2) in parallel → provision free GPU lanes (HF ZeroGPU + Colab bridge) & run E1/E2 benchmarks → chapter-2 captions/VO, MK-7..9, PixiJS bench.

## What exists and works right now
| Item | Status | Evidence |
|---|---|---|
| Monorepo + governance + registers | [Verified] | git (HEAD `f85183b`, pushed to GitHub) |
| Legacy production pipeline (reelforge 7.4, build_check, sprite/card pipelines, Remotion kit) | [Verified] — Reels 01–08 | `PRODUCTION-STATE.md` |
| **Motion Kernel TS — six ADR-0016 primitives** (project, pageGrid/pointAtU bend, hinge, strip-mesh curl, shadow/shade, camera target fn) | [Verified] tests 9/9 | `production/kits/antique-book-kit/src/kernel/` |
| **D1 Antique Book demo** (450f@30, 1080×1920) | [Measured] acceptance battery v2 ALL PASS | register §K/K.1 |
| **MK-5b integration (OPERATIONAL)** — emit-sidecar.mjs → assemble.py → audio-verify.py; VO byte-passthrough; tamper loud-reject | [Measured] on assembled output (53,408,608 B) | register §K |
| Session-002 validation register (A–I) + reviews + MANIFEST correction | [Verified] accepted | `docs/VALIDATION-REGISTER.md` |
| External Resource Register (12 shortlist + X1–X6 discoveries; GSAP licence verified) | [Verified] | `docs/EXTERNAL-RESOURCE-REGISTER.md` |
| Google Drive connector + agent bridge | [Verified] | `docs/EXTERNAL-SERVICES.md` |
| GitHub remote + deploy key (jatinvermaherein-jpg/curiosity-explained-studio) | [Verified] pushed `main` → `f85183b` | git log / remote |

## What is NOT yet done (honest)
- PixiJS (Experiment B) numeric benchmark — source-inspected only, bench deferred.
- Chapter-2 scene / caption+VO creative layer on D1 (demo muxes an integration-fixture VO).
- MK-7..MK-9 (gate profiles, gen-spec --out+stamps, determinism harness) — scheduled, not started.
- Security: bridge-secret **rotation PENDING owner decision** (runbook ready; never claim rotated/remediated).
- D6 caption_metrics.py legacy defect (work order, non-blocking).
- Infra: **zero-spend policy (ADR-0020)** — no billing/credit cards ever. Free stack decided: HF ZeroGPU ×2 + Colab T4 (bridge) + Drive glue; CPU renders stay canonical here. GPU lanes not yet provisioned (HF account good-standing >30 days check pending).

## Pending authorizations / user actions
1. Bridge-secret rotation scheduling (owner decision; runbook `docs/SECURITY-INCIDENT-2026-12-14.md`).
2. Nothing else blocks current work.

## Next actions (in order)
1. Stage-2 candidates on user word: PixiJS numeric bench (isolated) · chapter-2 scene (captions/VO) · sidecar emitter automation.
2. MK-7..MK-9 interleave.
3. D2+ demos per ADR-0016 primitive-growth rule (evidence-driven expansion only).

## Environment notes (current sandbox)
2 vCPU / ~2 GB RAM / no GPU / Debian 13 / Python 3.13 / Node 20 / Remotion 4.0.537 (D1 kit) + 4.0.231 (legacy) / ffmpeg via imageio binary. Render RAM measured: D1 segments peak 493–507 MB [Measured]. PYTHONPATH=/home/user/.pydeps + PATH=/home/user/bin required for legacy python/ffmpeg.
