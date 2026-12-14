# SECURITY INCIDENT — Bridge Secret Exposure (2026-12-14) + ROTATION RUNBOOK

**Classification:** credential exposure in conversation transcript · **Status:** REMEDIATION STAGED — FLIP HELD BY USER 2026-12-14 ("for now resist, we will do it soon"); secret remains compromised-but-contained under the no-echo rule until then · **Secret value must never appear in any document, chat, or log — this file intentionally contains none.**

## Incident record (retained per user order)

- **What:** during a debug curl on 2026-12-14, the bridge endpoint URL — which embeds the bus API secret as a URL path segment (`/api/<SECRET>`) — was echoed into the conversation transcript.
- **Exposure window:** transcript of the Arena session (user-visible; retained in session history).
- **Capability at risk:** bus API (post/inbox/ack/yt routes) for the arena-claude-bridge service. No other credentials (Drive, Railway account, YouTube) were exposed.
- **Containment taken:** strict no-echo rule in force since (all bridge calls use `curl -w '%{http_code}'` codes only; endpoint file read into a variable, never printed; `.bridge-secret` never cat'd). No further exposures occurred.
- **Residual risk:** anyone with transcript access holds the current secret → full rotation required.

## Rotation runbook (authorized process — USER executes the flip)

Prepared by Arena; values stay file-held. New secret is **staged** at `/home/user/.bridge-secret.next` (49 bytes incl. newline; never display it).

1. **USER — Railway:** set the bridge service's secret env var to the value from `.bridge-secret.next` (dashboard → service → Variables, or `railway variables set`). ⚠️ This restarts the service (~30 s downtime) — that is the one unavoidable step; do it between sessions.
2. **USER — connectors:** in BOTH claude.ai accounts, update the custom connector URL to the new `/api/<NEW-SECRET>` endpoint (the user pastes it, as at original setup).
3. **Arena — local flip:** `mv /home/user/.bridge-secret.next /home/user/.bridge-secret` + rewrite `.bridge-endpoint` to the new URL (both file-held; never printed).
4. **Arena — verify:** one silent `post` selftest (HTTP-code only) + inbox read.
5. **USER — retire:** delete/rotate any copy of the old secret held in connector config history.
6. **Arena — close incident:** mark this file CLOSED with date + verification result.

Until the flip: treat the current secret as compromised-but-contained (no-echo rule), and never build anything that puts the secret in model context, tool output, git, or the bus (STRUCTURE.md §8.0 secret-flow law stands).
