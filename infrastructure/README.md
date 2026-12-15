# Free-lane infrastructure (zero-spend policy — ADR-0020)

**Standing rule: no billing accounts, no credit cards, ever.** Everything here runs on free tiers.

| Lane | What | How the agent drives it |
|---|---|---|
| `colab/colab_bridge.py` | Colab free + T4 GPU (user selects T4 runtime) | Drive-mailbox: Arena drops job JSON in `studio-jobs/inbox/` via the Drive connector; bridge executes whitelist jobs; results in `outbox/` |
| `hf/zero-gpu-space/` | HF ZeroGPU Gradio Space (≤2 free, ~5 GPU-min/day, account >30 days good standing) | Gradio API (`/api/upscale`, `/api/generate`) via HTTPS; quota-aware (loud fail past budget) |

Rules in force: job whitelists only · no secrets in either lane (Colab Drive mount = auth; HF Space secrets if ever needed) · results always leave ephemeral disks immediately (Drive/workspace) · the Railway bridge stays untouched.

**What free tiers do NOT give:** persistent CPU render workers (HF Docker needs PRO = paid → excluded; GCP free needs a billing account → excluded). CPU rendering stays in the current Arena environment, which remains canonical.
