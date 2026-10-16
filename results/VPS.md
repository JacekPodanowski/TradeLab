# VPS · 2026-10-16 05:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 27m · restarts 9 · CPU 0.0% · mem 387 MiB of 1536 MiB (25%)
- **autoheal** running (healthy) · up 5d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 10h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 3m · restarts 2 · CPU 8.0% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 4h 27m · restarts 9 · CPU 0.3% · mem 55 MiB of 256 MiB (22%)
- **lab-sync** running · up 4h 27m · restarts 9 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 4h 25m · restarts 9 · CPU 0.0% · mem 527 MiB of 5632 MiB (9%)
- **trader** running (healthy) · up 18h 25m · restarts 0 · CPU 0.6% · mem 86 MiB of 256 MiB (33%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ c3ac4f5 (code 06bbd01) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 05:43 UTC (0m ago) · HEAD last moved 10-16 05:29 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 05:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 05:40 UTC (4m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-16 05:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 05:43 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader c49a63923721 · Lab c49a63923721 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 05:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T05:44:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"06bbd01","commit":"c3ac4f5","head_moved":"2026-10-16T05:29:00+00:00","last_fetch":"2026-10-16T05:43:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":387.1,"restarts":9,"service":"analyzer","state":"running","uptime_s":16040},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":469573},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.3,"restarts":0,"service":"db","state":"running","uptime_s":383560},{"commit":null,"cpu_pct":7.98,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":387.0,"restarts":2,"service":"harvester","state":"running","uptime_s":3797},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":55.3,"restarts":9,"service":"lab-api","state":"running","uptime_s":16043},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.6,"restarts":9,"service":"lab-sync","state":"running","uptime_s":16043},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":527.3,"restarts":9,"service":"research","state":"running","uptime_s":15956},{"commit":"a21d6984b525","cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.5,"restarts":0,"service":"trader","state":"running","uptime_s":66354}],"cron":{"lab_ops":{"at":"2026-10-16T05:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T05:40:04+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-16T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T05:43:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c49a63923721","bundle_pending":null,"lab_bundle":"c49a63923721","last_ok":"2026-10-16T05:43:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
