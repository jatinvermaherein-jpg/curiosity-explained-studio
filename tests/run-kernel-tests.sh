#!/usr/bin/env bash
# run-kernel-tests.sh — build each kit kernel into its own build/kernel (CJS) and run
# its acceptance suite. Clean-checkout safe: needs kit node_modules (tools/setup-deps.sh).
# Builder Brief P1-4 (2026-12-20). Env override: KBUILD=<dir> per-kit is set by npm test.
set -euo pipefail
cd "$(dirname "$0")/.."
fail=0
for kit in antique-book-kit mechanism-kit water-cycle-kit; do
  echo "=== kernel tests: $kit ==="
  if [ ! -d "production/kits/$kit/node_modules" ]; then
    echo "FAIL  $kit: node_modules missing — run tools/setup-deps.sh first"
    fail=1
    continue
  fi
  if ! (cd "production/kits/$kit" && npm test --silent); then
    fail=1
  fi
done
exit $fail
