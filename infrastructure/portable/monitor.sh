#!/usr/bin/env bash
# Usage: bash monitor.sh <cmd...>   |   bash monitor.sh --daemon
# Samples peak RSS (kB) via /proc; logs rss,cpu,disk to $STUDIO_LOGS/monitor.csv.
LOG="${STUDIO_LOGS:-/data/logs}/monitor.csv"
mkdir -p "$(dirname "$LOG")"
if [ "${1:-}" = "--daemon" ]; then
  echo "ts,rss_kb,disk_used_gb" >> "$LOG"
  while true; do
    rss=$(awk '/VmRSS/{print $2}' /proc/self/status 2>/dev/null || echo 0)
    du_out=$(du -sm "${STUDIO_DATA:-/data}" 2>/dev/null | cut -f1)
    echo "$(date +%s),$rss,$(( ${du_out:-0} / 1024 ))" >> "$LOG"
    sleep 30
  done
fi
peak=0
"$@" &
pid=$!
while kill -0 $pid 2>/dev/null; do
  rss=$(awk '/VmRSS/{print $2}' "/proc/$pid/status" 2>/dev/null || echo 0)
  [ "$rss" -gt "$peak" ] && peak=$rss
  sleep 0.5
done
wait $pid; rc=$?
echo "MEM peak RSS ~$((peak/1024)) MB, exit $rc"
exit $rc
