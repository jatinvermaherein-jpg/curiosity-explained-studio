#!/usr/bin/env bash
# setup-deps.sh — install every kit's node_modules from its committed package-lock.json
# (Builder Brief P2-8, 2026-12-20). Run once after a clean checkout:
#   bash tools/setup-deps.sh
# Fail-loud: `npm ci` exits non-zero when a lock or entry is missing.
set -euo pipefail
cd "$(dirname "$0")/.."
for kit in antique-book-kit airplane-remotion-kit mechanism-kit valley-kit water-cycle-kit \
           journal-kit component-spikes manim-science-kit/fusion/remotion-demo; do
  d="production/kits/$kit"
  [ -f "$d/package.json" ] || continue
  echo "=== npm ci: $kit"
  (cd "$d" && npm ci --no-audit --no-fund)
done
echo "ALL KIT DEPS INSTALLED"
# mirror frozen manim segments into the fusion demo's public dir (Brief P2-10)
mkdir -p production/kits/manim-science-kit/fusion/remotion-demo/public/segments
cp -f production/kits/manim-science-kit/segments/*.mp4 production/kits/manim-science-kit/fusion/remotion-demo/public/segments/
