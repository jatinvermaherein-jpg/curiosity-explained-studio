# FULL DOCUMENTATION AUDIT — 2026-12-16 (late), line-by-line + sync

_Owner directive: "read each and every docs line by line and sync all… moreover are you sure what is left? all benchmarks done? everything ok? all skills merged." Both collaborator lanes confirmed BLOCKED on platform usage limits the same day._

## 0. Method [Measured]
- Corpus assembled: root records + `VERSION` + `registry/*.md` + `docs/**` + `BENCHMARK-ARCHIVE/` + `EXPERIMENT-LOGS/` + `FAILURE-ARCHIVE/` + `HANDOFFS/` = **110 files, 10,032 lines** (`/tmp/ALLDOCS.txt`), read end to end in passes.
- Doctrine (`docs/doctrine/`, 24 files ≈ 4,300 lines) = creative law; stable; **no state conflicts found** (its internal conflict log in `CAPTIONS.md` §12 is deliberate and resolved there).
- State-bearing records cross-checked fact-by-fact against `docs/VALIDATION-REGISTER.md` (canonical for validation), `CURRENT_STATE.md` (canonical for status), `docs/TEAM-ASSIGNMENTS.md` (canonical for work).

## 1. Conflicts found and SYNCED (18 items; append-only where history, direct edit where live state)

| # | File | Problem | Fix |
|---|---|---|---|
| 1 | `CURRENT_STATE.md` | MAJOR stale: "D3 mid-build M7 executing", git `18f15fc`, D4/D5 queued, "MK-7..9 planned", "C5 skipped by owner order", "PixiJS not started (Claude 1)" | Full status sync: D3 PASSED w/ caveat + corrected · D4 6/6 (N9) · D5 5/5 (P8) · MK-7/8/9 delivered · C5 TESTED on T4 · git `13ecefc` · honest NOT-done list rewritten |
| 2 | `ANIMATION-LAB-STATE.md` | Demo slate D3 🔄/D4–D5 ⬜; MK-9 "future harness"; lab backlog lists MK-7..9 | Rows updated; backlog line struck through with delivery evidence |
| 3 | `WIP-STATE.md` | Latest block = "D3 M7 executing" | New current block appended (this audit + full state) |
| 4 | `MEMORY.md` (repo) | "Right now (2026-12-14, kickoff)" | Right-now block rewritten to 2026-12-16 late |
| 5 | `RELEASE_NOTES.md` | "In active development: D4 (render stage), D5 (specified) · Planned: MK-7–9" | Append-only baseline update added |
| 6 | `MASTER-ROADMAP.md` | Stage 6 "D3 mid-build" | Row → NEAR-CLOSED with per-demo evidence + remaining = owner verdicts |
| 7 | `docs/TEAM-ASSIGNMENTS.md` | A2 "[OPEN]" (delivered!), A3 status stale, A1 owner stale | A2 → DELIVERED · A3 → Claude 2 half done / Claude 1 `scene-gearcrank.ts` outstanding · A1 → Arena picks up · lane-status note appended |
| 8 | root `TEAM-ASSIGNMENTS.md` | Fragment ("does NOT change A1–A5 above" — no A1–A5 in the file) | Pointer line added: `docs/TEAM-ASSIGNMENTS.md` is canonical |
| 9 | `docs/INITIAL-STUDIO-COMPLETION-CHECKLIST.md` | D5 "in progress"; PixiJS "assigned to Claude 1"; MK-7–9 "☐"; Colab "C5 owner-skipped"; storage drill claim | 5 rows synced with evidence lines |
| 10 | `registry/capabilities.md` | "manim [Unavailable]"; "GPU [Unavailable]" with no Colab row | ManimCE = [Available] (.manim-tools, bench); **Colab T4 GPU row added [Available] — C5 PASS 2026-12-16** |
| 11 | `registry/engines.md` | Motion Kernel "[Proposed]" | → PRODUCTION-VALIDATED (D1–D5 + 9/9 + 36/36 + 28/28); ManimCE row added |
| 12 | `registry/skills.md` | 3 rows "Pending A2" | A2 final verdicts appended (haidrrrry MIT-reference · media-mcp EXCLUDED · samba techniques-only · algorithmic-art real copy) |
| 13 | `docs/SKILL-UTILISATION-REGISTER.md` | merge-state unsummarised | §D reconciliation table added (see §3 below) |
| 14 | 6 × dated status reports | Same-day events superseded parts (C5 "skipped", D3 "mid-build", 80/20 claim) | Append-only "DATED SNAPSHOT — superseded in parts" banner on each |
| 15 | `docs/reports/ANIMATION-CAPABILITY-STATUS.md` | States "runtime-share is now 80/20" — **conflicts with ADR-0023 amendment** (owner 2026-12-16: operative = 50/50, 80/20 = future option) | Covered by banner; recorded here as the one live FACT conflict found (append-only correction — the ADR governs) |
| 16 | `PRODUCTION-STATE.md` | "Claude motion review owed" | → RECEIVED (`REMOTION-KIT-V1-MOTION-REVIEW.md`) |
| 17 | `SESSION-LOG.md` | Missing D3-corrections / MK-7-9 / T4 entries | Entry appended (prior sessions' entries kept) |
| 18 | `KNOWLEDGE-INDEX.md` | No pointers to new QC tooling | Pointer line added |

Preserved untouched by design (append-only law / dated evidence): all `docs/reports/` historical content beneath the banners, `DECISIONS.md` entries, `VALIDATION-REGISTER.md` history rows, doctrine, HANDOFFS, archives, `memory/legacy/`.

## 2. "Are you sure what is left?" — the definitive remaining list (evidence-based)

**A. Owner gates (yours):**
1. D4 Valley — **N9 visual verdict** (battery 6/6 done; Drive `1AVunSQHGINPS4TDVlxHYN0XCeom-Y7tu`)
2. D5 Journal — **P8 visual verdict** (battery 5/5 + chain; Drive `11wR3WN-jyo-ofPAzKLP0v0SGGNiCY85j`)
3. Corrected D2 (F1–F3 fixed) — verdict (Drive `15bfnNDSgrNliQf1i7REQnSAPiqkzzVQ-`)
4. Corrected D3 (C1–C5 done) — verdict (Drive `1BEUDko0_EbrHqAD_IBLm1weAv1RQ8BBW`)
5. **SEC-1** bridge-secret rotation FLIP (30 s window; runbook ready; NEVER claimed rotated)
6. **HF Space token** decision (ZeroGPU deploy step)

**B. Engineering remaining (roadmap):**
| # | Item | Owner now | State |
|---|---|---|---|
| 1 | **A1 PixiJS Experiment B numeric benchmark** | **Arena (picked up — both lanes blocked)** | NOT STARTED — the only un-run benchmark in the plan |
| 2 | A3-1 `scene-gearcrank.ts` | Claude 1 (blocked) | outstanding — gates the A3 review close |
| 3 | A4 ManimCE `manim-science-kit` (≥3 scenes + MK-5b export proof) | Claude 1 (blocked) | assigned, not started |
| 4 | A5 2.5D component library | Claude 2 (blocked) | assigned, not started |
| 5 | ⑧ Integration of ④⑤⑥ outputs | Arena | after ④⑤⑥ |
| 6 | ⑨ Unified 2D/2.5D engine consolidation | Arena | after ⑧ |
| 7 | ⑩ First complete studio Short | Arena + owner | after ⑨ |
| 8 | Colab **E1** real GPU asset batch | Arena | **unblocked now (T4 released)** |
| 9 | Colab **E2** ZeroGPU quota behaviour | — | blocked on owner HF token |
| 10 | Storage/backup **restore drill** evidence | Arena | owed (snapshots exist; drill not yet run) |
| 11 | Fresh-agent restore doc + **mandatory fresh-agent release gate** | owner + fresh agent | at completion; genuine test (Arena must not do the work) |
| 12 | D6 caption_metrics.py legacy defect | work order | non-blocking |
| 13 | MK-P: `zoom_through`/`ink_bleed` engine parity (contract §3 backlog) | lab | backlog |

## 3. "All benchmarks done?" — NO. Honest ledger:

| Benchmark | Status | Evidence |
|---|---|---|
| Environment baseline B1–B10 | ✅ DONE | `BENCHMARK-ARCHIVE/2026-12-14-environment-baseline.md` + `docs/RENDER-BENCHMARK-BASELINE.md` |
| ManimCE Cairo bench | ✅ DONE | `d1349a6a`/`388e57b7` ×2, 2.2 s / 124 MB [Measured] |
| Per-demo render/RSS/determinism (D1–D5) | ✅ DONE | registers §K/§L/§L2/§M/§M2/§N/§P (each with double-render sha ×2) |
| ASoIaF frame-bake + loop MAD proofs | ✅ DONE | 4 × MAD 0.0, pack 92,051,132 B |
| MK-9 det-harness proof | ✅ DONE | `92e43d7b…` IDENTICAL [Measured] |
| C5 GPU op on Colab T4 | ✅ DONE 2026-12-16 | Tesla T4, exec 365 ms, artifact `22340a46…6dbf` |
| **A1 PixiJS textured-mesh vs canvas-2D bench** | ❌ **NOT DONE** | `experiments/pixi-bench/` does not exist — the plan's one outstanding benchmark |
| Colab E1 (real GPU asset batch vs quota) | ❌ NOT DONE | now unblocked (lane free) |
| Colab E2 (ZeroGPU quota behaviour) | ❌ NOT DONE | owner-token gated |
| D1 end-state MAD / sprite-bake 38/38 | ✅ DONE | §K / §B |

## 4. "All skills merged?" — NO, and the law says never claim so:

| Class | Count | Detail |
|---|---|---|
| External skills at PRODUCTION-VALIDATED | **0** | none has passed the full ladder into a shipped deliverable |
| Patterns adopted (docs-level) | 2 | stick-scene QC taxonomy · huashu gate/lint philosophy |
| Installed (7 × iArt MIT) | 7 | `.claude/skills/`; per-file usage logging starts next task |
| Licence-cleared reference | 1 | haidrrrry (MIT; rules diff required before any adoption) |
| Techniques-only | 1 | digitalsamba (qc.py report-only; `--fix` forbidden — it touches VO) |
| Deferred (licence) | 2 | remotion-dev/skills (no licence found) · GSAP (proprietary) |
| Rejected (permanent) | 4 | news-documentary-video-skill + video-talkcraft (non-commercial) · wstcpyt/manim-mcp + paulnegz/manim-mcp (insecure) |
| Pending | 2 | pixijs-skills (bundles with A1) · Manim extensions (A4) |

## 5. "Everything ok?" — Yes, with named caveats:
- All five demo chains are hash-consistent and tamper-rejecting; every battery re-run after corrections passed 8/8 (D2 §L2) and 8/8 (D3 §M2).
- One live-fact conflict found and recorded (item 15: the 80/20 claim vs the ADR-0023 amendment — **operative target = 50/50**).
- Security: SEC-1 rotation remains OUTSTANDING (never remediated claim). Zero-spend held (balance 0.00 through today's T4 job).
- Collaborator lanes: blocked on platform limits (owner-confirmed) — work reassigned, nothing lost (A2/A3-2 already landed).
