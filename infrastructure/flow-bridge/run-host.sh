#!/usr/bin/env bash
# flow-bridge owner-side launcher (M1) — run on YOUR machine.
# Starts the control API + a free cloudflared quick tunnel. Zero cost.
#
# Usage:
#   export FLOW_TOKEN='<token shown in the Arena file viewer>'   # one-time per shell
#   bash run-host.sh
#
# Prints a https://xxxx.trycloudflare.com URL near the top of the cloudflared log.
# Give ONLY that URL to the agent (it writes the endpoint file + runs the M1 probe).
# The token never needs to travel back to the agent or into any chat.
set -euo pipefail
cd "$(dirname "$0")"

: "${FLOW_TOKEN:?set FLOW_TOKEN first (from the Arena-presented .flow-bridge-token)}"
export PORT="${PORT:-8080}"

echo "== flow-bridge M1 host =="
echo "API   : http://localhost:$PORT  (health: /health, auth echo: /v1/echo)"
echo "TUNNEL: starting cloudflared quick tunnel (free, no account) ..."
echo "        copy the https://*.trycloudflare.com URL and send it to the agent."
echo

python3 server_skeleton.py &
API_PID=$!
trap 'kill $API_PID 2>/dev/null || true' EXIT

if command -v cloudflared >/dev/null 2>&1; then
  cloudflared tunnel --url "http://localhost:$PORT" 2>&1 | sed -u 's/^/[tunnel] /'
else
  echo "[tunnel] cloudflared not found — install: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/"
  echo "[tunnel] API is running locally only; the agent cannot reach it until the tunnel is up."
  wait $API_PID
fi
