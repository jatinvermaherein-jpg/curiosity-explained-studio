#!/usr/bin/env bash
# Startup: storage layout + sanity checks + process supervision (API, worker, monitor).
set -euo pipefail
for d in buckets/assets outputs backups logs cache tmp; do mkdir -p "$STUDIO_DATA/$d"; done
export STUDIO_TMP="$STUDIO_DATA/tmp"
command -v ffmpeg >/dev/null || { echo "FATAL: ffmpeg missing"; exit 1; }
python3 -c "import numpy, PIL, imageio_ffmpeg" || { echo "FATAL: python deps missing"; exit 1; }
node -v >/dev/null || { echo "FATAL: node missing"; exit 1; }
echo "studio-forge starting on :${PORT:-7860} (data=$STUDIO_DATA)"
bash /app/infra/monitor.sh --daemon &
python3 /app/infra/job_api.py &
API=$!
trap 'bash /app/infra/shutdown.sh; kill $API 2>/dev/null || true' SIGTERM SIGINT
wait $API
