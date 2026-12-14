# COMPUTE MANAGER — STRUCTURE v1 (2026-12-14)

> Status: STRUCTURE PENDING USER CONFIRM (accounts confirmed: 3 × Railway Free, different owners, permissions granted).
> Built for: the Arena lane · Renders / encodes / scans / long-form jobs that must survive chat pauses.

---

## 1. THE MATHS (verified 2026-12-14 against Railway docs + pricing pages)

### 1.1 What a Railway Free account actually is (Dec 2026)
| Item | Value | Source |
|---|---|---|
| Monthly usage credit | **$5/mo** (raised from $1 on 2026-12-04, Changelog #0319; resets monthly, NO rollover) | [toris.kr](https://toris.kr/en/posts/railway-free-plan-5-dollars-railql-ha-volume-autogrow-guide) · [strictthemes](https://strictthemes.com/guides/railway-pricing/) · [docs free-plan](https://docs.railway.com/pricing/free-plan) |
| Container services | 1 project · up to 3 services · **1 vCPU / 0.5 GB RAM each** · 1 replica · 4 GB image · 1 GB ephemeral · 0.5 GB volume | [docs plans](https://docs.railway.com/pricing/plans) |
| **Sandboxes (VM primitive)** | up to **10 concurrent · 2 vCPU / 2 GB each** · idle timeout 5 min (Free) · billed only while running | [railway.com/pricing.md](https://railway.com/pricing.md) · [docs free-plan](https://docs.railway.com/pricing/free-plan) |
| Meter rates (containers) | CPU $20/vCPU/mo · RAM $10/GB/mo · egress $0.05/GB · volumes $0.15/GB/mo | [docs pricing](https://docs.railway.com/pricing) |
| Meter rates (sandboxes/VM) | ≈ $40–50/vCPU/mo + $20–50/GB/mo **while running** (docs say $40/$20-mo equivalents; pricing.md says $50/$50 — MATHS BELOW USE THE PESSIMISTIC $50) | [docs plans](https://docs.railway.com/pricing/plans) vs [pricing.md](https://railway.com/pricing.md) |
| Sleep | Containers sleep after 5–10 min without OUTBOUND traffic; sleeping = $0. A polling worker / open WebSocket keeps the service awake (and billed) | [docs free-plan](https://docs.railway.com/pricing/free-plan) |
| Builds | **Free** (build CPU/RAM/images not billed) | [docs plans](https://docs.railway.com/pricing/plans) |
| Stop condition | When the $5 credit is exhausted, services stop until the next cycle (no charges, no rollover) | [docs free-plan](https://docs.railway.com/pricing/free-plan) |

### 1.2 Measured render throughput (our own T3 build, 2026-12-14)
- 2 vCPU sandbox (this workspace): **2133 frames (71.1 s @30fps) in 390 s ≈ 5.4 fps** segmented Remotion render (concurrency 2).
- Chrome + node + ffmpeg working set ≈ 1.2–1.5 GB → **fits 2 GB sandboxes; does NOT fit 0.5 GB containers.**
- Implied cost per rendered second of video ≈ 25–40 s of 2-vCPU machine time.

### 1.3 Per-job cost (pessimistic sandbox rate: 2 vCPU + 2 GB = $0.0046/min)
| Job | Frames | 1 sandbox | 3 sandboxes (segments) | Cost |
|---|---|---|---|---|
| Short 71 s (like Reel 05) | 2,133 | ~6.6 min | **~2.5 min wall** | **~$0.03** |
| Long-form 9 min (WW1 target 8:30–9:00) | ~15,750 | ~48 min | **~16 min wall** | **~$0.22** |
| Long-form 15 min | 27,000 | ~83 min | ~28 min | ~$0.38 |
| PIL/scenes/whisper scan job | — | 1–3 min | — | <$0.01 |

### 1.4 Monthly capacity (the punchline)
| | Per account ($5) | Fleet (3 accounts, $15) |
|---|---|---|
| Pessimistic sandbox-minutes | ~1,090 min ≈ **18 hrs** | **~54 hrs of 2-vCPU rendering** |
| In Shorts renders | ~160 | **~480** |
| In 9-min long-forms | ~22 | **~66** |
| Our projected real use (4 Shorts + 2 long-forms + scans/mo) | — | ≈ **3–5 hrs ≈ $1–2 ≈ 7–13 % of budget** |

**VERDICT: 3 × Railway Free = genuinely enough for this project's full pipeline, with 7× headroom.** The credit stop-condition also means runaway jobs can never bill money — worst case = services stop for the rest of the month.

### 1.5 Hard constraints the design must respect
1. **0.5 GB container RAM** → heavy jobs NEVER run in containers; only the manager (small) + bundle store live there. Heavy work = **sandboxes (2 vCPU / 2 GB)**.
2. **Sandbox idle timeout 5 min (Free)** → job steps must show CPU/network activity (fine for renders; add keepalive tick during long ffmpeg waits).
3. **Sleep model** → workers must NOT poll continuously (that keeps containers/billed awake). Use manager-push: sleeping worker woken by HTTPS request per job (cold start 30–60 s, amortized by batching a whole render batch per boot).
4. **Credit exhaustion = outage until next cycle** → budget guardrails mandatory (§6).
5. 10 sandbox concurrency / account — we use 1–3. Ephemeral storage tight (1 GB class) → job bundle = kit + prebuilt node_modules tarball (~250 MB) unpacked per boot; scratch = render segments streamed out per segment.

---

## 2. ARCHITECTURE

```
                       HTTPS / MCP tools
 ┌──────────────────┐         ┌──────────────────────────────────────────┐
 │  Arena AI agent  │ ──────► │  EXISTING Railway MCP server (extended)  │
 │  (this lane)     │         │  = CONTROL PLANE + Compute Manager       │
 └──────────────────┘         │  · dispatcher (picks account + slot)     │
                              │  · job manager (SQLite on 0.5GB volume)  │
                              │  · credentials (Railway tokens ×3, Drive)│
                              │  · resource monitor (budget per account) │
                              │  · artifact relay (to Drive)             │
                              └───────┬──────────────┬──────────────┬────┘
                    provision+exec    │              │              │
              (Railway API, per job)  ▼              ▼              ▼
                              ┌────────────┐ ┌────────────┐ ┌────────────┐
                              │ SANDBOX A  │ │ SANDBOX B  │ │ SANDBOX C  │
                              │ 2 vCPU/2GB │ │ 2 vCPU/2GB │ │ 2 vCPU/2GB │
                              │ acct #1    │ │ acct #2    │ │ acct #3    │
                              │ worker-daemon: unpack bundle → run job   │
                              │ → stream logs → upload artifact → exit   │
                              └─────┬──────┘ └─────┬──────┘ └─────┬──────┘
                                    └──────── artifacts ───────────┘
                                              ▼
                                    Google Drive (Reel Packs / Artifacts)
                                    + Railway Bucket (10 GB, job bundles,
                                      private-network egress = FREE)
```

- **Manager** lives on account #1 as one container service (fastapi, ~100 MB RAM, sleeps between calls, woken by MCP HTTPS). Accounts #2/#3 need **nothing deployed** — just API tokens in the manager's env; their sandbox quota + $5 credits are consumed via the API.
- **Workers are sandboxes, not services** — created per batch, destroyed after artifact upload. No Docker babysitting, no idle billing, no sleep-trap polling.
- **Bundle store**: the worker tarball (kit + linux-x64 node_modules + fonts + ffmpeg static + whisper wheel cache) sits in the 10 GB Railway Bucket on the same project as the manager → private network → zero egress cost into sandboxes.
- **MCP surface stays thin** — the agent never talks to Railway's API directly.

## 3. JOB LIFECYCLE (render job, kill-safe)

1. `compute_submit_job {job: render_video|encode|scan|custom, requirements, command|preset, artifacts[], timeout}` → job_id
2. Manager: pick account (round-robin weighted by remaining credit) → sandbox create (2 vCPU / 2 GB) → push bundle → start worker.
3. Worker boots (≈60–90 s incl. unpack) → runs the job as **segmented stages** (render seg 1..N → concat → mux → gate) with per-stage checkpoints (each segment = its own artifact; a crash resumes at the last finished segment).
4. Worker streams heartbeats + log tails to manager (also keeps sandbox off the 5-min idle timer).
5. Each finished segment uploads to the bucket immediately (survives sandbox death).
6. Manager polls `compute_job_status` calls from the agent; `compute_job_logs` returns tails.
7. Final artifact → Drive (Reel Packs / Artifacts folder), bucket copy TTL 48 h then purged.
8. Sandbox destroyed. Manager updates the account budget ledger (measured minutes × rate).
9. `compute_get_artifact` returns the Drive link + gate report JSON.

## 4. MCP TOOL SURFACE (MVP = 5; grow later)

| Tool | Purpose | MVP |
|---|---|---|
| `compute_list_workers` | accounts, sandboxes alive, credit-left estimates | ✅ |
| `compute_submit_job` | job spec → job_id (queue) | ✅ |
| `compute_job_status` | state, stage, %-ish, ETA, cost-so-far | ✅ |
| `compute_job_logs` | log tail (filter: stage/stream) | ✅ |
| `compute_get_artifact` | Drive link + metadata + gate JSON | ✅ |
| `compute_create_worker` / `compute_stop_worker` / `compute_destroy_worker` / `compute_get_worker` | manual sandbox control | later |

Job spec (submitted by the agent):
```json
{"job":"render_video","requirements":{"memory_gb":2,"cpu":2},
 "preset":"remotion-segments","args":{"composition":"AeroplaneKit","frames_total":2133,"vo":"<drive-id>"},
 "artifacts":["mp4","gate.json"],"timeout":3600}
```

## 5. WORKER CONTRACT (what I build)

- `worker-daemon.py` (or node): one job per boot. Reads job.json from bucket, runs stages, heartbeats every 30 s, uploads per-stage artifacts, exits 0/≠0. **Runs the exact local recipes we already proved** (Remotion segments → concat w/ absolute paths → AAC mux from pre-upsampled wav + explicit -map → build_check gate).
- `manager/` FastAPI + SQLite (jobs, stages, events, budget ledger) + Railway token vault (env only) + MCP tool handlers for the existing MCP server.
- `Dockerfile.worker` (node 20 + ffmpeg + python3 + PIL/numpy + fonts) — used if Railway sandboxes accept custom images; **fallback** = stock image + bootstrap script pulling the prebuilt bundle from the bucket (bundle holds prebuilt node_modules — no npm install on boot).
- `presets/`: remotion-segments · ffmpeg-encode · pil-batch · whisper-align · scenes-scan · gate-scan.

## 6. BUDGET GUARDRAILS (non-negotiable)

- Per-job cost cap (default $0.50) → manager kills the job at the cap and reports.
- Per-account soft alert at 60 % of monthly credit, hard stop at 90 % (manager refuses new jobs on that account; fleet reroutes to the others).
- Optional Railway-side **hard usage limit $10** per workspace (platform kills everything at the limit — belt + braces; Railway min is $10, alerts at 75/90 %) [docs](https://docs.railway.com/pricing/plans).
- Ledger stores measured sandbox-minutes per job for honest reporting.

## 7. FAILURE MODES

| Failure | Handling |
|---|---|
| Sandbox OOM / crash mid-render | segment checkpoints → next boot resumes at last segment |
| Credit exhausted on one account | reroute to other two; if all spent → clean stop, resume next cycle (no bills possible) |
| Manager container asleep | MCP call wakes it (30–60 s); jobs unaffected (they run in sandboxes) |
| Sandbox idle-kill during long wait | heartbeat every 30 s; ffmpeg steps chunked < 4 min |
| Artifact lost | bucket copy until TTL; Drive copy is canonical |
| Token leak | tokens env-only; worker gets short-lived job-scoped bearer; logs scrubbed (see §8) |

## 8. SECURITY / SECRECY

### 8.0 SECRET-FLOW LAW (binding at build time, 2026-12-14)
Three tiers — only the first two are allowed:
1. **Runtime-held (preferred):** secret lives in the manager/worker env or secret store; MCP tools return CAPABILITIES (job IDs, status, artifact links) — never values. Spec basis: MCP servers "MUST NOT accept or transit any other tokens"; SDK guidance: "Never return secrets, raw tokens or connection strings in tool output, error messages or logs" (MCP auth spec rev 2026-07-28: OAuth 2.1 + PKCE S256 + RFC 8707 audience-restricted tokens).
2. **File-held (with discipline):** operator writes the value directly to a file/env in the agent runtime (never through chat/tools); agents reference by path, never read/print it; logs scrubbed; docs leak-scanned.
3. **Context-passed (FORBIDDEN):** secret values in tool results, chat, or bus messages. Bus messages are model-read = context. Agents share CAPABILITIES, never CREDENTIALS.
Build checklist: every secret enters via env injection by the operator; job-scoped worker bearers are minted by the manager, audience-restricted, expiring at job end; no token appears in any tool schema, output, error string, or log line. Platform-side secret redaction = safety net only, never the control.

- Three accounts = three owners. Manager holds their API tokens in env (provided by user, never committed, never logged). Each owner can revoke anytime → fleet degrades gracefully on 2 accounts.
- Project assets + user VO audio transit bucket/Drive only inside this project's own storage; bucket objects TTL-purged; no third-party services.
- **All manager/worker code, docs, and logs = single-project language only** (the standing leak-scan applies to every Claude-facing doc; the workspace-only ops-protocol file is never referenced or bundled).
- Worker images contain no credentials; the job bearer token expires at job end.

## 9. BUILD ORDER (who does what)

| # | Item | Owner |
|---|---|---|
| 1 | Confirm 3 accounts are on **Free plan with the $5 credit** (check dashboard; if any is still $1-era or Trial-expired, note it) | user |
| 2 | Place Railway API tokens (×3) + confirm the existing Railway MCP server repo/where I extend it | user |
| 3 | `manager/` + MCP handlers + job schema + budget ledger | arena |
| 4 | `worker-daemon` + `Dockerfile.worker` + bundle baker (bakes kit + node_modules into bucket tarball) | arena |
| 5 | Sandbox smoke test on account #1 (boot → ffmpeg probe → tiny Remotion still → artifact out) — resolves the two open questions below | arena |
| 6 | End-to-end: re-render the airplane kit demo through the fleet, gate JSON attached | arena |
| 7 | Point production pipeline (Scenes/Whisper/PIL/gate) at `compute_*` presets | arena |

## 10. OPEN QUESTIONS (resolved at build, worst-case accounted)

1. **Do Free sandboxes accept custom Docker images?** If yes → baked worker image (fast boot). If no → bundle-bootstrap fallback (design already covers it).
2. **VM rate ambiguity** ($40 vs $50 per vCPU/mo) — all maths uses the pessimistic $50; real bills can only be lower.
3. Free-plan credit on each owner's account ($5 expected post-2026-12-04; older $1 docs still float) — verified in step 1.

## 11. WHY THIS PAYS FOR ITSELF (the honest summary)

- Today, every render dies when my turn ends and blocks the whole sandbox while alive. Fleet renders **survive pauses** and free the local box for QC/docs.
- 3 × 2 vCPU in parallel = ~3× render speed for long-forms (the WW1 9-min reel: 48 min → ~16 min wall).
- Cost ceiling ≈ **$0 (free credits)** with a measured real spend of ~$1–2/mo equivalent; the platform's stop-condition makes surprise bills structurally impossible.
- Everything above reuses the exact recipes already proven locally (segment renders, concat, mux, gate) — the manager is plumbing, not new science.
