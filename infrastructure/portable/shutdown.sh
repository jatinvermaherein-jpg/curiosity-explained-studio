#!/usr/bin/env bash
# Graceful shutdown: flush logs, let in-flight job finish (max 30s), final marker.
touch "$STUDIO_TMP/SHUTDOWN" 2>/dev/null || true
for i in $(seq 1 30); do
  [ -f "$STUDIO_TMP/JOB_RUNNING" ] || break
  sleep 1
done
echo "studio-forge stopped $(date -Is)" >> "$STUDIO_LOGS/lifecycle.log" 2>/dev/null || true
