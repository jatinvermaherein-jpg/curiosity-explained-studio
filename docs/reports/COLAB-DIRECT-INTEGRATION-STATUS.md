# COLAB DIRECT INTEGRATION STATUS — 2026-12-16

_Objective (owner): a **separate direct execution path Arena → Google Colab**, official free-tier workflow, no second Claude–Arena bridge, no unattended workers, no paid compute. Full evidence: `docs/reports/COLAB-DIRECT-INTEGRATION-REPORT.md` (Tests C1–C8) · `docs/FREE-COMPUTE-OPERATIONS.md`._

## Headline
**The direct path WORKS.** Arena executes bounded jobs on free Colab T4 via the **official `google-colab-cli` v0.8.1** (Apache-2.0; Google blog 2026-06-05) and retrieves hash-verified artifacts. No custom worker, no polling mailbox in the default path.

## Questionnaire answers
| Question | Answer | Evidence |
|---|---|---|
| Has the official CLI been inspected? | **YES** | source + licence pinned `infrastructure/colab/colab-cli-requirements-pinned.txt` |
| Installed in Arena's environment? | **YES** | isolated venv `/home/user/.colab-tools` + shim `infrastructure/colab/colab-shim.sh` (isolated `HOME=/home/user/.colab-home`; sandbox `~/.config` is a root-owned FILE) |
| Can Arena authenticate securely? | **YES** | PKCE OAuth via the CLI; token stays in the isolated HOME; lesson recorded: auth codes bind to the minting process — FIFO live-session pattern |
| Free account eligible runtime? | **YES** | **Tesla T4 free-tier verified ×4**; `--high-mem` = Pro-only → never used; L4/A100/H100 = paid → permanently excluded |
| Execute a local Python script remotely? | **YES** | `colab run` = the approved bounded-job primitive (C3 first test; whitelist job pattern) |
| Retrieve output directly? | **YES** | artifacts returned to workspace + `/content/`-absolute-path rule recorded |
| Verify file hashes? | **YES** | artifact SHA-256 `ee57e9e93a8ed97e1432bccc16c2df78fa516bf5faf29c59a9cc3eadf9c3a450` identical VM + local + ×3 runs |
| Release runtime safely? | **YES** | verify-then-stop; orphans reaped via `colab stop -s <endpoint>` / `--all` |
| Has a real GPU operation been tested? | **NO — C5 SKIPPED by owner order (2026-12-15)** | `tests/colab/c5_gpu_test.py` ready; runs free on T4 at any time on owner word |

## If the CLI breaks: fallback
`googlecolab/colab-mcp` (official local MCP, Apache-2.0) = **fallback C8**, inspected and documented. The Drive-mailbox worker (`infrastructure/colab/colab_bridge.py`) is demoted further: **fallback only, not the default Colab solution** (owner principle restated 2026-12-16). Protocol lessons retained: no delete-on-read, idempotent jobs, result hashes.

## Guardrails (all held)
No second Claude–Arena bridge built · no prohibited unattended Colab worker · no persistent sessions/keep-alives/`colab ssh` · no paid compute units, no billing, no cards (ADR-0020) · deliverable renders stay pinned to the canonical CPU host (ADR-0013 determinism) — GPU produces **inputs**, never final frames.

## Remaining work
- C5 GPU smoke (owner-gated, script ready).
- Wire one real GPU workload (e.g. asset-foundry diffusion batch = E1 benchmark) when a production need exists — recorded against `RENDER-BENCHMARK-BASELINE.md` §3 template.

---
> **DATED SNAPSHOT — superseded in parts (2026-12-16 late doc audit).** Later same-day events: D3/D4/D5 built + batteried (D3 PASSED w/ quality-compromise caveat; D2 F1–F3 + D3 C1–C5 corrections executed) · MK-7/8/9 delivered · **C5 GPU TESTED PASS on Tesla T4** (owner released the lane; the "C5 skipped/owner-gated" lines above are historical) · ADR-0023 amendment: operative runtime-share = **50/50**, 80/20 = future option only. Live state: `CURRENT_STATE.md` + `docs/VALIDATION-REGISTER.md` + `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.
