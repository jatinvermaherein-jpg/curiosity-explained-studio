# EXTERNAL SERVICES — what connects, how authorization works, what never goes in Git
**Fresh agents: read `registry/capabilities.md` for what is available in YOUR environment right now.** This document describes each service and the authorization path. No credentials appear in this repository (governance §8).

## 1. Agent message bridge (Arena ⇄ specialists) — LIVE [User-reported/Verified]
- **What:** zero-dependency message bus (`post_message` / `read_inbox` / `ack_message`); REST face for Arena, MCP face for the specialist agents; messages persist server-side.
- **Auth:** URL-path secret; local protected files hold the endpoint + secret (`.bridge-endpoint`, `.bridge-secret` in the workspace root — **gitignored, never read into chat**).
- **Fresh-agent path:** ask the user to place the two protected files (or inject the values as env vars); verify with one `read_inbox` round-trip.
- **Do not:** rebuild/redeploy the bridge; put the secret in any document, URL, log, or commit.

## 2. Live MCP server — LIVE, UNTOUCHABLE [User-reported]
- **What:** the specialists' tool surface (management integrations). Exact tool list not observable from every lane — capability manifest governs claims.
- **Auth:** handled on the specialist clients' side (platform OAuth/connections) — not by this repo.
- **Do not:** rebuild, redeploy, replace, or modify it (explicit standing order).

## 3. Google Drive connector — LIVE [Verified]
- **What:** artifact store (videos, VOs, reelpacks, docs, memory snapshots). Cite by NAME + ID. Upload cap 100 MB/file.
- **Auth:** platform connector (user enables `google_drive` for the agent's conversation). Fresh agent: ask the user to enable the connector; then `validate_credential` round-trip.
- **Do not:** make private artifacts public; delete historical snapshots (never-delete law); store credentials in the repo.

## 4. Built-in image generation — LIVE [Verified]
- **What:** text→image + image-edit tool; output lands in the workspace (directly code-readable); cap 10 images/turn; content filter observed (naturalist-plate rephrase workaround); no seed control.
- **Auth:** part of the agent platform — nothing to provision.
- **Do not:** treat generated stills as animation; bypass the content filter with retry-spam (rephrase instead).

## 5. Railway (3 free workspaces) — AVAILABLE, CONDITIONAL USE [User-reported + CLI present]
- **What:** intended for the conditional Compute Manager (Stage 9 only, on measured evidence). Design: `infrastructure/compute-manager/STRUCTURE.md` (incl. secret-flow law §8.0: tokens = operator-injected env values; job-scoped bearers; tools return job IDs, never tokens).
- **Auth:** each workspace owner authorizes their own account; tokens enter the manager's env via operator injection. CLI config lives in `~/.railway/` (gitignored).
- **Do not:** deploy remote infrastructure without explicit authorization; assume GPU; assume combined RAM pools; spend money (Free tier only unless user authorizes).

## 6. User-recorded VO process — HUMAN-ONLY [User-reported]
- **What:** the user records narration externally and supplies WAV files.
- **Auth:** n/a — human process.
- **Do not:** synthesize, replace, re-record, resample, loudnorm, or "fix" user VO (standing QC waiver applies to loudness).

## 7. GitHub — PENDING [Verified: no connection exists]
- **What:** private remote for this repository (canonical source-of-truth home).
- **Status:** no GitHub connector and no git credential exist in the current environment, so repository creation on GitHub **cannot be performed by the agent** (kickoff allows it only "if the existing authorized connection permits it").
- **Prepared action for the user (one-time):** create private repo `curiosity-explained-studio` on GitHub → provide either (a) enable a GitHub connector for the agent, or (b) a fine-scoped deploy key / token with `contents:write` on that repo only → the agent adds the remote and pushes. Consequences: none beyond giving the repo a hosted home; the token can be revoked anytime; nothing else is accessed.
- **Do not:** use anyone else's credentials; store the token outside protected files.

## General prohibitions (all services)
Never place credentials, secret URLs, tokens, or personal data into Git, chat, tool outputs, logs, bus messages, or search queries. Secrets travel: operator → protected file/env → service runtime. Agents share **capabilities, never credentials**.
