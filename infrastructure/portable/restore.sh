#!/usr/bin/env bash
# Restore latest backup into /data and verify hashes.
set -euo pipefail
TAR=$(ls -t "$STUDIO_DATA"/backups/studio-*.tgz | head -1)
(cd "$(dirname "$TAR")" && sha256sum -c "$(basename "$TAR").sha256")
tar -xzf "$TAR" -C "$STUDIO_DATA"
echo "restored: $TAR"
