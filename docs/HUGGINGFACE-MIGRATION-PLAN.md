# HUGGING FACE MIGRATION PLAN (preparation only — no cutover authorized)

_Plan date: 2026-12-14 · Status: **DECIDED 2026-12-14 — free-only (user).**_

> **DECISION + STANDING POLICY (2026-12-14): NO BILLING, NO CREDIT CARDS — EVER.** Only free tiers are permitted. Consequences recorded below; options A (HF PRO) and D (GCP — requires a billing account) are **excluded by policy**, not by engineering. **Chosen: Option B (HF free-only) + Google Colab free T4 as the GPU lanes** (user has Colab T4 runtime selected). Zero-spend policy = ADR-0020.
>
> | Free lane | Provisioning | Capabilities | Limits to respect |
> |---|---|---|---|
> | HF ZeroGPU Gradio ×2 | HF account **in good standing (verified email + >30 days old)** | GPU bursts (diffusion/upscale/transcribe) via Gradio API; quota-aware wrapper `infrastructure/hf/zero-gpu-space/` | ~5 GPU-min/day total; Gradio SDK only; no Docker spaces (PRO-only) |
> | Colab free + T4 | User's Google account (T4 selected in runtime dialog) | GPU/CPU batch jobs via Drive-mailbox bridge `infrastructure/colab/colab_bridge.py` | Sessions die (~90 min idle / 12 h); results must leave immediately |
> | Arena sandbox (current env) | existing | **CPU rendering stays here — canonical host** | unchanged |
> | Google Drive | existing connector | mailbox + durable storage + recovery layer | unchanged |
>
> **Revised benchmark plan:** Tests A–D stay defined (they run the moment any paid/persistent host is ever authorized — not expected). The zero-spend validation set = **E1** (Colab T4 batch: GPU asset job timed against quota) and **E2** (ZeroGPU job via Gradio API + quota behavior), both compared to `RENDER-BENCHMARK-BASELINE.md`. Infrastructure prep for a Docker host (`infrastructure/portable/`) remains in-repo, dormant. Per user order: **no Railway cancellation, no bridge shutdown, no production replacement, no final migration until benchmark evidence supports it AND the user authorizes the switch.** The validated current environment remains the fallback until the replacement passes acceptance._

## 1. Target verification (required before treating HF as confirmed)

Verified against Hugging Face docs + independent trackers (reads dated 2026-12):

| Question | Verified answer | Source |
|---|---|---|
| CPU Basic specs | **2 vCPU, 16 GB RAM, 50 GB disk, no GPU** — matches our target | [docs](https://huggingface.co/docs/hub/en/spaces-gpus) |
| Disk persistence | **Ephemeral — wiped on every restart.** The old "persistent storage" setting is deprecated/ignored. Durable data = **Storage Buckets** (S3-like, mountable as volume; 100 GB private free / 1 TB on PRO / $18 per TB-mo after) or dataset repos | [docs](https://huggingface.co/docs/hub/en/spaces-overview), [tracker](https://fastero.com/blog/hugging-face-spaces) |
| **Account eligibility — CRITICAL** | **Creating Gradio or Docker Spaces on cpu-basic requires a PAID plan** (PRO $9/mo personal; Team/Enterprise for orgs). Without a subscription, creation fails **HTTP 402**. Free accounts: Static Spaces + up to **2 Gradio Spaces on ZeroGPU** (good standing = verified email + account >30 days) | [huggingface_hub docs](https://huggingface.co/docs/huggingface_hub/main/en/guides/manage-spaces), [overview](https://huggingface.co/docs/hub/en/spaces-overview) |
| Sleep behaviour | cpu-basic: sleeps after **48 h inactivity**, auto-wakes on any request (visitor waits out the cold start). Custom sleep times require paid hardware. Paused = not billed | [docs](https://huggingface.co/docs/hub/en/spaces-gpus) |
| Pricing | CPU Basic **$0/hr hardware** (but see eligibility); CPU Upgrade 8 vCPU/32 GB $0.03/hr; T4-small $0.40/hr; A10G-small $1.00/hr (24 GB VRAM); A100 $2.50/hr. Billing per minute only while Starting/Running; no cost during build; failing Spaces auto-suspend | [pricing](https://huggingface.co/docs/hub/en/spaces-gpus) |
| ZeroGPU (free) | 5 GPU-min/day on free accounts (shared RTX PRO 6000, up to 96 GB); PRO raises to ~40 min/day + $1/10 min credits; Gradio SDK only | [tracker](https://www.stork.ai/es/hugging-face-spaces) |
| Runtime env | Secrets + variables arrive as **environment variables** (Gradio & Docker). `HF_SPACE_DISK_GB` exposes disk size. Each git commit auto-rebuilds/restarts the Space | [docs](https://huggingface.co/docs/hub/en/spaces-overview) |
| Ports/network | One proxied HTTP port (default **7860**); outbound network allowed | [docs](https://huggingface.co/docs/hub/en/spaces-overview) |

**Verdict:** the target hardware (2 vCPU / 16 GB / 50 GB ephemeral / CPU-only) is real and well-suited, but the **free Docker-Space premise no longer holds**. Decision required:

| Option | Cost | What we get | What we give up |
|---|---|---|---|
| **A. HF PRO (recommended)** | $9/mo | Docker Space on cpu-basic (the exact target) + up to 10 ZeroGPU spaces + ~40 GPU-min/day + 1 TB buckets + protected visibility | $9/mo; still sleep-on-idle after 48 h (fine for our burst rhythm; our own keepalive requests are legitimate traffic) |
| **B. Free-only** | $0 | 2 ZeroGPU Gradio spaces (5 GPU-min/day), 100 GB bucket, static spaces | **No CPU Docker worker** — CPU rendering stays in the Arena sandbox; migration = GPU-burst offload only |
| **C. Hold** | $0 | — | Migration prep stays shelf-ready; benchmarks wait for a decision |

No recommendation is executed until the user picks. All three keep Railway + bridge untouched.

## 2. Migration architecture (both environments live during validation)

```
Arena sandbox (control plane: authoring, orchestration, docs)      [UNCHANGED]
   │  HTTPS: POST {SPACE_URL}/jobs  (primary control channel)
   │  Fallback: Drive mailbox pattern (job-request/result files)   [bridge pattern, proven]
   │  Existing Railway MCP bridge (bus) — untouched, remains the Claude-comms path
   ▼
HF Space "studio-forge" (worker): Docker, cpu-basic 2vCPU/16GB/50GB ephemeral
   /data/buckets  → Storage Bucket volume (DURABLE: assets, outputs, logs, caches)
   /app           → source baked into image + git (durable by construction)
   jobs: render-segment · reconstruct (reelforge) · transcribe · analyze · assets
   ZeroGPU companion "forge-gpu" (Gradio) for GPU bursts (diffusion/upscale) — quota-aware
   ▼
Google Drive (recovery layer / never-delete set)  ← backup.sh mirrors /data/outputs
```

- **Secrets:** HF Space "Secrets" (encrypted) as env vars only (`STUDIO_JOB_TOKEN`, bridge/Drive creds). Never in git, never in logs, never in the image. Same discipline as the bridge-secret runbook.
- **No Railway changes.** The bridge continues serving Arena↔Claude; the Space is an additional worker, not a replacement service.
- **Determinism (ADR-0013):** pin Remotion/Chrome versions identically on both hosts; until a byte-parity bake-off passes, **each deliverable is rendered end-to-end on ONE host** and its hashes recorded there. Never mix segments across hosts inside one deliverable.

## 3. Required migration benchmark (Tests A–D)

Run on the Space, and (control) in the current environment. Repro commands below assume the portable scaffold (`infrastructure/portable/`) inside the container; `/data` = the bucket mount.

**Test A — Existing production (Wrinkly Fingers reconstruction)**
```bash
# inside container (assets mounted from /data/buckets/wrinkly/{artwork,plates,sources})
export PATH=/app/bin:$PATH PYTHONPATH=/app/pydeps:$PYTHONPATH
cp /data/buckets/wrinkly/sources/build-spec.json /tmp/recon/ && cd /app/production/engine
python3 reelforge.py --spec /tmp/recon/build-spec.json --out /data/outputs/testA.mp4
python3 ../engine/video-analysis/deep_motion.py /data/outputs/testA.mp4   # + 4 siblings
# acceptance: exit 0; 5-timestamp gray correlation ≥ 0.98 vs shipped FINAL; decoded-PCM md5 == e0cf63e6…; build_check 16p/0w/1f (VO waiver)
```

**Test B — 2D rendering (airplane kit, representative scene)**
```bash
cd /app/production/kits/airplane-remotion-kit
npx remotion render src/index.ts AeroplaneKit /data/outputs/testB.mp4 --frames=0-299
# acceptance: exit 0; frame-0 thumbnail law; caption ≤85c law on sampled stills; no seam flash
```

**Test C — 2.5D rendering (D1 scene = genuine mesh deformation + camera)**
```bash
cd /app/production/kits/antique-book-kit
npx remotion render src/index.ts AntiqueBook /tmp/seg-0-225.mp4 --frames=0-224
npx remotion render src/index.ts AntiqueBook /tmp/seg-225-450.mp4 --frames=225-449
node tools/emit-sidecar.mjs /tmp 450 /data/buckets/wrinkly/sources/vo.wav /tmp/segments.json
python3 /app/production/engine/assemble.py /tmp --out /data/outputs/testC.mp4
# acceptance: battery 8/8 (§K/K.1/K.2 thresholds) + double-render sha256 identical
```

**Test D — D1 full pipeline + restart behaviour**
```bash
# Test C output + tamper test (expect loud HASH MISMATCH, exit 1):
python3 - <<'EOF'
# flip one byte of /tmp/seg-0-225.mp4, re-run assemble.py, assert exit != 0
EOF
# restart behaviour: write /data/outputs/marker-$(date +%s); docker restart / HF restart;
# re-run /app/healthcheck.sh → 200; marker + outputs still present (bucket durable); /tmp state gone (expected)
```

**Recorded per test (compare vs `docs/RENDER-BENCHMARK-BASELINE.md`):** peak RSS (`/proc` sampler or `monitor.sh`), CPU utilisation, wall time, fps (frames/wall), `du -sh` storage deltas, exit codes/stability, visual quality (stills + MAD/battery metrics), determinism (sha256 double render), post-restart persistence. **Do not assume 16 GB RAM = faster** — our renders are CPU-bound; the comparison is empirical.

## 4. Acceptance criteria for the switch (all required)
1. Tests A–D pass on the Space with metrics recorded and compared side-by-side.
2. Determinism law holds on the Space (double render sha256-identical) and deliverable hashes recorded per host.
3. Backup/restore drill passes (restore.sh reproduces an output from the bucket + Drive mirror).
4. Secrets law: zero credentials in git/logs; Space secrets only.
5. User explicitly authorizes cutover in writing. Until then: current environment = canonical, Space = experimental.

## 5. Migration safety (binding, from the order)
Do NOT: cancel Railway · shut down the bridge · replace the production environment · delete workspace data · change working production architecture for the new host · expose credentials · migrate untested experimental components into the stable pipeline. Both environments stay available during validation; the validated current environment remains the fallback until acceptance passes and the user authorizes.

## 6. Rollback
At any point: stop calling the Space (pause it from HF settings to stop even idle costs on paid hardware); all canonical work continues in the current environment exactly as today. No data loss possible by construction — the Space holds no unique originals (bucket + Drive mirrors + git).
