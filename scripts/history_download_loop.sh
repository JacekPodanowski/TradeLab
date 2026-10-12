#!/usr/bin/env bash
# Run scripts/history_download.py until it finishes cleanly: a crash or a dropped connection only costs a
# short pause (until the research container answers again, 5 min at most), because every month is saved as it goes. One copy at a time. Log: data/logs/history_download.log
# It runs inside the research container: the bars come through the Trader (TRADER_URL resolves there).
#
#   HIST_WORKERS=7 HIST_SYMBOLS="USDCHF JP225" bash scripts/history_download_loop.sh   (optional: workers, symbols; default 3, all)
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
for try in $(seq 1 50); do
    echo "=== $(date -u +%FT%TZ) start (try $try)" >> "$LOG"
    docker compose exec -T research python -X faulthandler scripts/history_download.py --log "$LOG" ${HIST_WORKERS:+--workers "$HIST_WORKERS"} ${HIST_SYMBOLS:+--symbols $HIST_SYMBOLS} > data/logs/history_download.out 2>&1
    code=$?
    if [ "$code" -eq 0 ]; then
        echo "=== $(date -u +%FT%TZ) done" >> "$LOG"
        exit 0
    fi
    if [ "$code" -eq 2 ]; then                   # no Trader configured: retrying won't help
        echo "=== $(date -u +%FT%TZ) not configured: $(tail -1 data/logs/history_download.out)" >> "$LOG"
        exit 2
    fi
    echo "=== $(date -u +%FT%TZ) exited with $code, restarting when the research container is back" >> "$LOG"
    # relaunch as soon as the research container answers again (a restart on new code takes ~10 s); wait up to 5 min
    for _ in $(seq 1 60); do
        sleep 5
        docker compose exec -T research true >/dev/null 2>&1 && break
    done
done
echo "=== $(date -u +%FT%TZ) gave up after 50 tries" >> "$LOG"
exit 1
