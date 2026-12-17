# A1–A3 DELIVERY SCAN REPORT — Claude-lane handoff (Drive `A1-A3-delivery.zip`)

**Date:** 2026-12-16 · **Scanned + verified by:** Arena · **Source:** Google Drive `1b_dfQINIxutslxmtgsZvF5_BisdkoBGg` (A1-A3-delivery.zip, 12,359,929 B)
**Status:** VERIFIED + MERGED (commits listed §4). Two findings recorded (§3) — one CONFIRMED live defect in an accepted kit.

---

## 1. Delivery contents (36 files scanned)

| Item | What | Verdict |
|---|---|---|
| `production/kits/mechanism-kit/src/tests/scene-gearcrank.ts` | A3p1 gear-train + crank-slider test scene (10 animated parts, closed-form poses, `meshPhase` derivation) | **MERGED** |
| `docs/reports/A3-GEARCRANK-REPORT-CLAUDE-1.md` | the lane report (21 checks, findings, commit list) | **MERGED** |
| `docs/reports/A1-PIXIJS-BENCH-REPORT.md` | Claude 1's own A1 bench (different sandbox, its own numbers + §4 defect finding) | **MERGED as `A1-PIXIJS-BENCH-REPORT-CLAUDE-1.md`** — our canonical `A1-PIXIJS-BENCH-REPORT.md` (Arena run + ADR-0026) stays the primary source; the lane report is complementary evidence (one canonical source per fact) |
| `experiments/a3-gearcrank-verify/**` | verify.mjs + mutate.sh + render-sheet.mjs + golden-pose.sha256 + outputs | **MERGED** |
| `experiments/pixi-bench/**` | full bench harness + result JSONs + frames | **MERGED** |

## 2. Verification — reproduced by Arena in this environment

| Check | Result |
|---|---|
| `node experiments/a3-gearcrank-verify/verify.mjs` | **21 passed, 0 failed** |
| Golden pose snapshot (6 fixed θ) | sha256 `4a266f8f821e3162…` **MATCHES** |
| Fresh-process determinism | **PASS** (identical snapshot) |
| `bash experiments/a3-gearcrank-verify/mutate.sh` | **5/5 mutations killed** (rod stretch · half-tooth phase · z-order · hidden state · ratio typo) |

Kernel tests: 36/36 (mech-kernel) per the lane, compiled via esbuild. A3 acceptance criteria (implementation + determinism + tests + depth audit + motion review pending) — **implementation and determinism now proven; Claude 2 motion review remains the open A3 gate** (report explicitly: "Claude 2 motion review is still required before any merge to scene.ts").

## 3. Findings (no hidden issues — both recorded)

### F-A3-1 — D2 rod-length defect: **CONFIRMED LIVE** in `production/kits/mechanism-kit/src/scene.ts:78-79`
`pistonX(th) = G1.c[0] − crankSliderPos(th).x` mirrors the piston left, but `pinAt(th)` uses the unmirrored pin (θ). The drawn rod (pin→piston) length varies **0.23 … 0.87 against ROD_L 0.55 (±58 %)**. The D2 battery (8/8 `e4933769…`) did not cover rod-length constancy; the mutation harness proves the class of bug is detectable (M1: "rod uses θ instead of θ+π" → caught).
**Correct convention (from the delivery scene, measured rod error 9e-16):** evaluate the kernel at **θ+π**, pin = r(cosθ, sinθ), piston = −x(θ+π).
**Status: DEFECT CONFIRMED — fix PROPOSED, NOT applied.** Rationale: `scene.ts` is owner-accepted D2 output; the fix changes rendered geometry, and the delivery's own governance requires the Claude 2 motion review before scene.ts merges. Awaiting owner/manager word to patch + re-pin the D2 battery.

### F-A3-2 — D1 perspective-UV defect (from lane A1 report §4) [Measured in lane sandbox]
D1 `drawSheet` textures one full-height quad per strip → affine UV error **70.6 texels** mid-sequence (hero camera); invisible at the top-down end state the battery checked. `canvas-rows` fix = error 70→2.6 texels at −6 % fps. **Status: DEFECT RECORDED — fix deferred to D1 maintenance pass** (does not affect shipped Shorts' accepted end states).

## 4. Merge manifest (per the lane's commit list)
`scene-gearcrank.ts` · `A3-GEARCRANK-REPORT-CLAUDE-1.md` · `A1-PIXIJS-BENCH-REPORT-CLAUDE-1.md` (renamed) · `experiments/a3-gearcrank-verify/**` · `experiments/pixi-bench/**` — merged by Arena (lane has no push rights).

## 5. Open items carried forward
1. **Claude 2 motion review of scene-gearcrank** (A3 acceptance gate) — before any scene.ts adoption.
2. **Owner decision:** patch D2 rod convention (F-A3-1) + re-pin battery, or note-as-accepted defect.
3. D1 `canvas-rows` UV fix (F-A3-2) into the D1 maintenance backlog.
4. `meshPhase` kernel proposal (lane [Proposed]) → ADR backlog.
5. `tools/depth-audit.mjs` table-module generalisation → backlog.
