#!/usr/bin/env bash
# Run scripts/history_download.py until it finishes cleanly: a crash or a dropped connection only costs a
# 5-minute pause, because every month is saved as it goes. One copy at a time. Log: data/logs/history_download.log
#
#   bash scripts/history_download_loop.sh            (Windows, detached: see research/DATA_SOURCES.md)
cd "$(dirname "$0")/.." || exit 1
mkdir -p data/logs
LOG=data/logs/history_download.log
LOCK=data/logs/history_download.lock
if [ -f "$LOCK" ] && kill -0 "$(cat "$LOCK")" 2>/dev/null; then
    echo "already running (pid $(cat "$LOCK"))"; exit 0
fi
echo $$ > "$LOCK"
trap 'rm -f "$LOCK"' EXIT
PY=.venv/Scripts/python
[ -x "$PY" ] || PY=.venv/bin/python
for try in $(seq 1 50); do
    echo "=== $(date -u +%FT%TZ) start (try $try)" >> "$LOG"
    "$PY" -X faulthandler scripts/history_download.py --log "$LOG" > data/logs/history_download.out 2>&1
    code=$?
    if [ "$code" -eq 0 ]; then
        echo "=== $(date -u +%FT%TZ) done" >> "$LOG"
        exit 0
    fi
    echo "=== $(date -u +%FT%TZ) exited with $code, restarting in 5 min" >> "$LOG"
    sleep 300
done
echo "=== $(date -u +%FT%TZ) gave up after 50 tries" >> "$LOG"
exit 1
