# FLOW BRIDGE — design (2026-12-20, v1 — design + M1 harness; NOTHING deployed)

**Goal:** a private, authenticated bridge that lets this chat turn ideas into Google Flow
videos: agent (this chat) does concept/storyboard/prompts/image assets → control API →
browser worker (owner machine, owner's signed-in Flow session) → MP4s returned.
**Status:** DESIGN + M1 test harness written. Deployment is **owner-gated** (see Constraint
Collisions). Nothing runs anywhere yet.

## 0. Reality check on the plan's "make-or-break" (measured, not assumed)
The pasted plan says session-side HTTPS reachability is unproven. **It is proven in this
sandbox (2026-12-20):** outbound HTTPS works via `bash` (npm ci ×9, pip download, git push
all ran from this session). Authenticated POSTs via `curl`/`python urllib` work the same way.
So step 4 connectivity = NOT the open question. The two real open questions are:
(1) **deployment authorization** (Railway standing limit — below), (2) **secret channel**.

Secret channel = the **established pattern** (same law as the existing Colab bridge):
- Endpoint + token live in **workspace files** `~/.flow-bridge-endpoint` / `~/.flow-bridge-token`
  (gitignored; treated like `.bridge-secret`: NEVER in chat, docs, commits, or logs).
- The token is generated at deploy time (≥128-bit random), shown to the owner ONCE on the
  deploy host, saved by the owner into the workspace file. It is never pasted into this chat.
- If the token leaks: rotate by regenerating on the host and rewriting the file.

## 0b. M0 DECISIONS (owner, 2026-12-20) + PROVISION FINDING
- C1 = **WAIVED for a new separate Railway service** (existing `energetic-miracle` project untouched).
- Worker = **Railway-hosted** (owner choice) · C2-C4 = **accepted** (owner credits, automation risk known, non-commercial out stands).
- **PROVISION FINDING (2026-12-20):** `railway init --name flow-bridge` → *"Free plan resource provision limit exceeded."* The free plan has no provisionable resources left (existing service holds the allowance). **Railway-hosted API + Railway-hosted worker both require a PAID Railway plan** (billable → needs explicit spend authorization under zero-spend). Free alternative = API + worker on owner machine behind a free tunnel (cloudflared), Google session local.

## 1. Constraint collisions with standing laws (OWNER DECISIONS REQUIRED)
| # | Law | Collision | Resolution needed |
|---|---|---|---|
| C1 | **"no Railway changes"** (hard limit since 2026-12-14) | Plan deploys a Railway API | Owner must explicitly waive for a **NEW separate Railway service** (existing job_api/bridge service untouched), or choose the own-machine + tunnel option |
| C2 | **zero-spend** | Railway usage billing; Flow credits | Any spend is on the owner's accounts and needs explicit authorization. Agent-side stays free (no paid APIs called by me) |
| C3 | **Honesty** | Browser automation of Google Flow may violate Google ToS and can risk the account (verification/CAPTCHA/ban). Pause-for-human reduces but does not remove this | Owner accepts the risk knowingly; worker NEVER bypasses checks or auto-retries past limits (plan agrees) |
| C4 | **non-commercial out** (hard limit) | Flow outputs | Outputs registered non-commercial unless the owner reverses the limit |
| C5 | **provenance law** | Flow outputs are AI-generated assets | Every MP4/asset gets a register row: job id, model, prompt hash, assets used, date — sha256 BEFORE registering |
| C6 | **parts-not-compositions** (ADR) | If Flow clips feed our pipeline | Flow clips = parts/plates only; our engine remains the compositor |
| C7 | **insecure MCP excluded** | If exposed as MCP | v1 = plain HTTPS REST + local probe scripts (no MCP surface). Any future MCP = full security audit first |

## 2. Architecture (annotated)
```
THIS CHAT (concept, storyboard, prompts, generate_image assets)
   │  HTTPS + Bearer token (from workspace file; never in chat)
   ▼
CONTROL API (Railway — OR owner machine + tunnel; owner decides)
   /health (open, minimal) · /v1/echo (auth ping, M1) · assets · jobs · queue
   ▼ (queue; jobs return immediately — never a long-held HTTP connection)
BROWSER WORKER (owner machine RECOMMENDED — Google session stays local)
   Playwright + persistent Chrome profile (private, never leaves owner machine)
   session check → upload refs → prompt/settings → generate → watch → download MP4
   PAUSES FOR HUMAN on CAPTCHA/reauth/verification. No infinite retries. No limit bypass.
   ▼
PRIVATE STORAGE (owner machine or private volume): MP4s + refs + manifests
```

## 3. API v1 (the plan's table + studio law)
| Endpoint | Purpose | Auth |
|---|---|---|
| `GET /health` | api + worker liveness (queue depth only) | open |
| `GET /v1/echo` | connectivity/auth proof (M1) | Bearer |
| `POST /v1/assets` | upload image/reference clip → asset id | Bearer |
| `POST /v1/jobs` | queue Flow job {prompt, asset_ids, model, aspect, settings} → job id (202, quick return) | Bearer |
| `GET /v1/jobs/{id}` | status/progress/errors (queued·running·done·failed·paused-human) | Bearer |
| `GET /v1/jobs/{id}/video` | completed MP4 (or 404/409 if not done) | Bearer |
| `POST /v1/jobs/{id}/cancel` | cancel where supported | Bearer |

Job rules: unguessable ids (uuid4) · rate limit (job_api precedent: token + whitelist +
401/400 fail-loud) · one job at a time per account (Flow credit safety) · job records persist
(JSON/SQLite on the API host) · every response logs to owner-side only, never secrets.

## 4. Milestones (evidence-based — "running code, never doc claims")
| M | Deliverable | Acceptance evidence |
|---|---|---|
| M0 | Owner decisions C1–C4 (this ask) | recorded in WIP-STATE |
| M1 | Deploy minimal `/health`+`/v1/echo` + token; **this chat calls it from the sandbox** | status codes recorded (200/401 matrix like job_api live test), register row |
| M2 | Job API v1 + queue + persistence | probe script does a fake job lifecycle end-to-end |
| M3 | Worker v1 on owner machine (Playwright, pause-for-human) | worker runs a MANUAL-assisted real Flow submission, screenshots + job record |
| M4 | First real idea→Flow video through the bridge from this chat | MP4 + sha256 + provenance register row + owner acceptance |

## 5. Security checklist (before any deploy)
- [ ] Token ≥128-bit random, owner-held, workspace file, gitignored, never in chat/logs
- [ ] HTTPS only; no secrets in URLs (Authorization header)
- [ ] /health minimal (no versions/paths leak); /v1/* all 401 without token (M1 matrix)
- [ ] Rate limit + max body size on /v1/assets; asset ids unguessable
- [ ] Chrome profile + cookies NEVER leave owner machine; never uploaded anywhere
- [ ] Worker: pause-for-human on any Google security interstitial; NO CAPTCHA solving; NO auto-retry storms; credit-budget kill switch
- [ ] Kill switch: owner can stop worker/API instantly; jobs = cancellable
- [ ] Provenance rows for every output (C5)
