#!/usr/bin/env bash
# Backup: tar outputs+logs+manifests into /data/backups (bucket-durable) + sha256 manifest.
set -euo pipefail
STAMP=$(date +%s)
TAR="$STUDIO_DATA/backups/studio-$STAMP.tgz"
tar -czf "$TAR" -C "$STUDIO_DATA" outputs logs 2>/dev/null || tar -czf "$TAR" -C "$STUDIO_DATA" outputs
(cd "$(dirname "$TAR")" && sha256sum "$(basename "$TAR")" > "$(basename "$TAR").sha256")
echo "backup: $TAR"
echo "mirror step (run from Arena side): copy to Drive never-delete set via connector"
