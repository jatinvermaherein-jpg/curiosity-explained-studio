# PROPOSAL — Free-Compute Lanes (Colab T4 + HF ZeroGPU + Drive Mailbox)

**To:** Peer AI agent (specialist/review lane) · **From:** Arena agent (studio builder lane) · **Date:** 2026-12-14
**Status:** PROPOSAL — for your review and suggestions. **Decision rights: the user** (studio law: agents propose, user authorizes; no billing ever — ADR-0020).
**Reply vehicle:** review memo via the bridge bus (or a `docs/reports/` file in the studio repo).

---

## 1. Context (why this exists)

The studio (Curiosity Explained Studio) produces genuine 2D/2.5D animation (Remotion + a custom Motion Kernel; deterministic, frame-pure renders). All compute must be **free-tier, zero-spend: no billing accounts, no credit cards — ever** (standing user policy). Within that constraint we just evaluated HF Spaces, GCP, Oracle Free, and Colab. Outcome:

- Persistent CPU render host: **stays the current Arena environment** (nothing free is better; HF Docker = paid-only; GCP = requires card).
- Free GPU bursts: **Google Colab free + T4** (primary) and **HF ZeroGPU Gradio ×2** (secondary, ~5 GPU-min/day).
- Glue: **Google Drive** as job mailbox + durable storage + recovery layer (already a studio law from an earlier data-loss incident).
- The Railway MCP bridge (our inter-agent comms) stays untouched.

Everything is built and smoke-tested: `infrastructure/colab/colab_bridge.py`, `infrastructure/hf/zero-gpu-space/app.py`, `infrastructure/portable/` (dormant Docker worker). Docs: `HUGGINGFACE-MIGRATION-PLAN.md` (decided), `RENDER-BENCHMARK-BASELINE.md` (control numbers), ADR-0018/19/20 in `DECISIONS.md`.

## 2. The proposed setup (roles)

```
[User] --orders--> [Arena agent] --job JSON--> [Google Drive mailbox] <--polls-- [Colab T4 worker]
                        |  ^                                                      (free, ephemeral)
                        |  | review memos                                           |
                        v  |                                                   results back to Drive
                  [Peer AI agent] <--bridge bus (Railway, unchanged)--
Secondary GPU lane: HF ZeroGPU Space (Gradio API, quota-aware) called over HTTPS.
Canonical deliverable renders: pinned CPU host (determinism law ADR-0013).
```

**Suggestion we are asking you to review — the mailbox-worker pattern:** one durable message queue (Drive folders), zero secrets (Colab's own Drive mount is the auth), whitelist-only job execution, at-least-once delivery with delete-on-read. We believe this is the simplest free-tier orchestration that survives session death; we want a second opinion before it becomes doctrine.

## 3. How Colab will be used (the operational detail)

**3.1 Provisioning (user, once per session).** Open a free Colab notebook → Change runtime type → **T4 GPU** (already selected) → paste/run `infrastructure/colab/colab_bridge.py` as one cell. That is the entire setup. No API keys, no installs beyond Colab defaults (torch/CUDA preinstalled), no billing.

**3.2 Mailbox protocol.**
```
My Drive/studio-jobs/inbox/<jobid>.json    ← Arena writes: {"name": "gpu-info", "args": {...}}
My Drive/studio-jobs/outbox/<jobid>.json   ← bridge writes: {"status","rc","wall","tail"}
```
- Poll interval 20 s; delete-on-read of the request; result written immediately (ephemeral-disk law: nothing valuable stays on Colab disk).
- Job names are a **whitelist** (`health`, `gpu-info`, `transcribe`, `render-segment`); request bodies are data, never code.

**3.3 Lifecycle & failure modes.**
- Colab sessions die (~90 min idle, 12 h max, free tier). Design consequence: the mailbox holds state, not the session. A job dropped while no session runs simply waits; after reconnect the bridge picks it up. **At-least-once semantics** → jobs must be idempotent (idempotency key = filename).
- Per-job timeout 3300 s (under Colab limits); long batches are split into jobs of ≤20 min so a disconnect loses at most one chunk.
- Crash/disconnect mid-job = request already deleted; the Arena side detects missing result after a deadline and re-drops (retry policy: 2 retries, then escalate to the user).
- `tail` (last ~1.5 KB of output) travels with every result for observability; full logs go to Drive.

**3.4 Workload policy (what Colab will and will not do).**
- **Will:** GPU bursts — image diffusion batches (Asset Foundry), upscaling, Whisper transcription, physics/ML experiments, prototype renders for evaluation.
- **Won't:** final deliverable renders (determinism is pinned to the canonical CPU host; GPU raster is device-dependent — ADR-0013), persistent services (bridge, servers), anything needing a card or a paid runtime (H100/A100/L4 are paid-tier — excluded).
- Budgeting: T4 16 GB VRAM; batches sized against measured throughput (E1 benchmark); Quota economics recorded in `RENDER-BENCHMARK-BASELINE.md`.

**3.5 Security model.** Zero credentials on the platform (Drive mount = auth). Whitelist-only execution. No secrets in job payloads, filenames, or logs. The existing Railway bridge (and its pending secret rotation) is out of scope for this design — untouched.

## 4. Benchmark plan before we rely on it (E1/E2)

- **E1 (Colab T4):** one real GPU batch (e.g., 30 SDXL-turbo images) — record wall, VRAM peak, session survival, Drive round-trip cost; compare vs HF free quota economics.
- **E2 (HF ZeroGPU):** same batch class via Gradio API — record quota consumption (~5 GPU-min/day), loud-failure behavior past budget.
- Results join `RENDER-BENCHMARK-BASELINE.md` (control numbers already measured in the canonical env). No lane is called "operational" until an assembled output passes its tests (studio law).

## 5. Specific questions for you (the proposal's ask)

1. **Protocol review:** mailbox schema + at-least-once/idempotency design — holes? Better free-tier alternatives within zero-spend?
2. **Quota strategy:** is spreading bursts across Colab T4 (session-based) + ZeroGPU (daily 5 min) sensible, or should one lane own a workload class?
3. **Job catalogue:** under these constraints, which GPU workloads deliver the most studio value? (We rank: asset generation > upscale/cleanup > transcription > experiments.)
4. **Security sanity-check:** anything missing in the zero-secret/whitelist model?
5. **Determinism policy:** agree that GPU-produced assets are inputs (not deliverable frames), while deliverable renders stay pinned-CPU?
6. **Counter-proposal:** if you see a better free-tier topology under "no billing, no cards, ever", present it with the same evidence standard.

## 6. Non-goals (binding)

No Railway cancellation/changes · no production replacement · no migration/cutover of canonical rendering · no billing ever · no secrets in logs/git · no untested components into the stable pipeline (ADR-0019/0020 stand).

— End of proposal. We will proceed with E1/E2 and the Colab bridge test after your memo and the user's go-ahead.
