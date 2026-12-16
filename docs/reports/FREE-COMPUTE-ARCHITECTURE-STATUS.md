# FREE-COMPUTE ARCHITECTURE STATUS — 2026-12-16

_Principle (owner, restated): **Arena controls Colab directly when supported; Drive stores durable assets + recovery records; the existing Railway bridge handles Arena–Claude communication. Drive-mailbox polling is NOT the default Colab solution. No paid services, subscriptions, cards or credits — ADR-0020._*

## Lane status
| Lane | Role | Status | Evidence |
|---|---|---|---|
| **Arena sandbox CPU** | CANONICAL production host (authoring + all deliverable renders) | PRODUCTION-VALIDATED | D1/D2/D3 + ASoIaF renders, all batteries |
| **Google Colab free (T4)** | GPU bursts via **direct CLI** | TESTED | C1–C4/C6/C7; T4 ×4; sha-identical artifacts |
| **HF ZeroGPU ×2** | secondary GPU bursts (quota-aware Gradio) | PARTIALLY IMPLEMENTED | app `infrastructure/hf/zero-gpu-space/`; Space `idk-who-iam/curiosity-motion-studio` registered PRIVATE; deploy awaits user token; free tier ≈5 GPU-min/day, account-good-standing rule |
| **Google Drive** | durable assets, recovery layer, memory snapshots, collaborator materials | PRODUCTION-VALIDATED | never-delete set; ASoIaF handoff + outputs stored; memory sync `1WydWJe22Qahil7jVz_CJE5dDkrGdgPku` |
| **Railway free** | host of the live MCP bridge (bus + YT tools) — **untouchable** | PRODUCTION-VALIDATED (as bridge host only) | evaluated as an independent control-plane host → **NOT ADOPTED**: no demonstrated need; do not expand its role |
| **Cloudflare Workers Free** | — | DOCUMENTED ONLY | not surveyed; no need → do not add infrastructure |
| **Custom MCP / adapters** | Drive-mailbox `colab_bridge.py` = fallback; bus = existing, untouched | IMPLEMENTED (fallback) | direct CLI superseded the mailbox as the default path |

## Is a simpler direct architecture found? — YES
The 2026-12-14 proposal's mailbox-worker topology has been **superseded in practice**: `google-colab-cli` gives Arena direct, authenticated, hash-verifiable execution on free T4 with no server, no polling loop, and no custom code path. The stack is now:

```
Arena ──colab run (official CLI, PKCE)──► Google Colab free T4   [GPU bursts; inputs only]
Arena ──render/QC──► canonical CPU host                           [all deliverables, ADR-0013]
Arena ◄──bus (Railway, unchanged)──► Claude collaborators
Google Drive = durable store + recovery + materials               [never-delete law]
HF ZeroGPU = optional secondary burst lane (deploy pending)
```

## Benchmarks still owed before lanes are called "operational" for production
- **E1** (Colab T4 real batch — blocked on C5/owner go) · **E2** (ZeroGPU quota behaviour — blocked on deploy). Neither blocks animation development (owner rule: infrastructure must not stop animation work).

---
> **DATED SNAPSHOT — superseded in parts (2026-12-16 late doc audit).** Later same-day events: D3/D4/D5 built + batteried (D3 PASSED w/ quality-compromise caveat; D2 F1–F3 + D3 C1–C5 corrections executed) · MK-7/8/9 delivered · **C5 GPU TESTED PASS on Tesla T4** (owner released the lane; the "C5 skipped/owner-gated" lines above are historical) · ADR-0023 amendment: operative runtime-share = **50/50**, 80/20 = future option only. Live state: `CURRENT_STATE.md` + `docs/VALIDATION-REGISTER.md` + `docs/reports/DOC-AUDIT-LATE-2026-12-16.md`.
