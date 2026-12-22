# INITIAL STUDIO COMPLETION — ACCEPTANCE CHECKLIST (evidence-filled at gate time)

_Owner master governance update 2026-12-16 §1.1. Every box needs EVIDENCE (commit/artifact/number), not intent. Status labels: ☐ not started · ◐ in progress · ☑ evidenced · ✗ failed. Nothing is checked without evidence (standing evidence law)._

## A. Animation & engine
- ☐ **D1–D5 demonstrated and accepted** (D1 ☑ · D2 ☑ accepted + F1–F3 corrections executed · **D3 ☑ PASSED — accepted WITH quality/detail compromises (caveat everywhere); C1–C5 corrections executed + battery 8/8** · D4 ☑ owner-ACCEPTED 2026-12-16 "all gate of mine passed" (§N) · D5 ☑ owner-ACCEPTED 2026-12-16 (§P)) — _sync 2026-12-21: all five owner-accepted; box stays ☐ only because the FRESH-AGENT gate (D) and owner final acceptance (E) are the formal release evidence._
- ☐ **Core Motion Kernel validated across animation categories** (◐ 9/9 kernel + 36/36 mech + 28/28 hydro PASS; add D4 spatial category evidence)
- ☐ **Unified 2D/2.5D production architecture operational** (◐ Remotion+kernel pattern proven in D1–D3; unify = sequence item ⑨)
- ☐ **ManimCE integrated into actual production workflow** (◐ bench deterministic `d1349a6a`; production kit + MK-5b export proof assigned to Claude 1)
- ☑ **PixiJS evaluated + adoption decision documented** — A1 bench executed (Arena, 2026-12-16): canvas-2D ≈2.3× faster than PixiJS 8.23.0/SwiftShader on the canonical host, both lanes byte-deterministic, no fidelity advantage → **ADR-0026 DEFER PixiJS** (re-eval triggers recorded). Reports: `docs/reports/A1-PIXIJS-BENCH-REPORT.md` + `A1-PIXIJS-BENCH-REPORT-CLAUDE-1.md` (UV-accuracy probe: D1 affine 70.6-texel error → canvas-rows fix landed in studio-look Step 0).
- ☐ **Reusable animation component library established** (☐ A5 assigned to Claude 2)
- ☐ **Asset Foundry + image-generation workflow operational** (◐ ASoIaF pipeline proved decompose/heal/key/QA; `docs/ASSET-FOUNDRY-REGISTER.md` opened; formalise foundry ops = Lab charter §5)
- ☐ **Animation QC + visual regression system operational** (◐ batteries + depth-audit + palette probes + determinism hashing; **MK-7/8/9 consolidation DELIVERED 2026-12-16: gate profiles d2–d5 + run-gates.py + det-harness.py — proven**; full-battery profile runs happen at each demo close)
- ☐ **Deterministic rendering + production assembly validated** (☑ double-render sha256 D1/D2/D3 + MK-5b tamper exit-1; keep per-new-kit)
- ☐ **MK-7–9 completed or explicitly accepted as deferred** (◐ **DELIVERED + proven 2026-12-16, register §J2** — gate profiles, gen-spec --out+stamps (ADR-0014), det-harness IDENTICAL proof)

- _SYNC 2026-12-21 (post-Shorts):_ **Shorts #1 (coin) + #2 (hand-drawn) picture-complete** — det ×2 PASS + GRADED + QC (§BB/§BF); their sound-mix+VO tails + owner publish = the Stage 8 evidence when done. **E1-style GPU asset batch DONE** (Colab T4 handdrawn plates, §BD — replaces "E1 real GPU batch = next" in §C). Component library A5 evidence exists (`docs/reports/A5-COMPONENT-LIBRARY.md`, spike `aa6edfd8…`×2) — codification into the release kit remains.

## B. Production pipeline (each operational/validated)
- ☐ Research + claim-sheet workflow (☑ doctrine engine verified — extend with fresh-agent walkthrough)
- ☐ Script + voiceover workflow preserved (☑ faster-whisper breakdown proven)
- ☐ Asset planning + generation (◐ → Asset Foundry formalisation)
- ☐ Animation + rendering workflows (◐ D1–D3 validated; D4/D5 pending)
- ☐ Caption, audio + QC stages validated (☑ build_check 11 hard/7 soft + audio-verify)
- ☐ Thumbnail + production archive workflows documented (☑ covers + MANIFEST zips; document in WORKFLOWS)
- ☐ Publishing remains owner-controlled (☑ standing law)

## C. Infrastructure
- ☐ **Direct Arena→Colab integration validated under eligible free-tier rules** (☑ C1–C4/C6/C7 PASS · **C5 GPU TESTED PASS on Tesla T4 2026-12-16 (owner released lane)** · runbook `docs/COLAB-RUNBOOK.md` done · E1 real GPU batch = next)
- ☐ Stable production environment protected (◐ monitor.sh + pinned deps; keep)
- ☐ Storage + backup procedures tested (◐ Drive snapshots + memory chain; add restore drill evidence)
- ☐ Production dependencies pinned (☑ kit package.json exact versions + registry/dependencies tiers)
- ☐ Portability + restoration documented (◐ Docker portability audit + colab-shim; finish fresh-agent restore doc)
- ☐ Security incidents + credentials properly handled (◐ SEC-1 + bridge-secret rotation **OUTSTANDING** — never claim remediated until done; no paid infra ☑)

## D. Agent restoration & production test (MANDATORY GATE)
- ☐ Fresh Production Agent created in separate conversation (owner performs)
- ☐ Receives production instructions + released studio (tag checkout)
- ☐ Discovers approved skills/tools via registers
- ☐ Restores environment < 1h (`ONBOARDING.md` path)
- ☐ **Produces a completely new Short** (genuine — Arena does NOT do the work)
- ☐ Passes established production QC
- ☐ Archives deliverable (MANIFEST + Drive)
- ☐ Operates without Arena's experimental workspace

## E. Final gate
- ☐ Owner formally accepts the initial studio release
- ☐ Owner authorizes the organisational transition (then `docs/FUTURE-ORGANISATIONAL-TRANSITION.md` executes)
