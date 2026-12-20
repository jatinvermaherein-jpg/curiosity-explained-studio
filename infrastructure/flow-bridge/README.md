# flow-bridge — owner-machine host (M1)

Free path (2026-12-20 owner decision): API + worker run on the owner's machine behind a
free cloudflared tunnel. Zero new spend. Google session stays local.

## M1 launch (5 steps)
1. Install `python3` + `cloudflared` on your machine
   (https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/).
2. Copy this folder to your machine (or `git clone` the repo and use `infrastructure/flow-bridge/`).
3. Get the token: the Arena agent presents `.flow-bridge-token` in the file viewer —
   copy it into a shell: `export FLOW_TOKEN='...'` (it never goes back into chat).
4. `bash run-host.sh` → note the printed `https://xxxx.trycloudflare.com` URL.
5. Send ONLY that URL to the agent. It writes the endpoint file and runs `probe.py`.
   M1 PASS = /health 200 · /v1/echo 200 with token · 401 without · 401 wrong token.

## What's next (see docs/FLOW-BRIDGE-DESIGN.md)
- M2: job API v1 (assets/jobs/queue) on this same host.
- M3: Playwright worker on this machine with your signed-in Chrome profile
  (pause-for-human on any Google security step; no CAPTCHA bypass; no retry storms).
- M4: first real idea → Flow video through the bridge.

## Security (standing laws)
- Token: ≥128-bit, workspace file, gitignored, never in chat/docs/commits/logs.
- Chrome profile + cookies never leave this machine.
- Quick-tunnel URL changes on restart — just send the new URL; the token stays the same.
