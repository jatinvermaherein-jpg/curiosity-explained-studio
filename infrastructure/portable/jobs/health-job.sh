#!/usr/bin/env bash
# Example whitelisted job: proves the worker executes and reports metrics.
set -euo pipefail
echo "worker alive $(date -Is)"; ffmpeg -version | head -1; node -v; python3 -V
