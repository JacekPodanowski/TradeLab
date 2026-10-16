# VPS · 2026-10-16 22:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 40m · restarts 3 · CPU 0.0% · mem 154 MiB of 1536 MiB (10%)
- **autoheal** running (healthy) · up 6d 3h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 3h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 38m · restarts 0 · CPU 7.3% · mem 390 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10h 42m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 42m · restarts 3 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 10h 40m · restarts 3 · CPU 0.0% · mem 582 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 11h 14m · restarts 0 · CPU 0.5% · mem 165 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 6fafa25 (code 2dfbc32) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 22:52 UTC (0m ago) · HEAD last moved 10-16 22:41 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 22:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 22:50 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-16 22:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 22:52 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 22:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T22:53:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2dfbc32","commit":"6fafa25","head_moved":"2026-10-16T22:41:33+00:00","last_fetch":"2026-10-16T22:52:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":154.5,"restarts":3,"service":"analyzer","state":"running","uptime_s":38453},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":531311},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":445297},{"commit":null,"cpu_pct":7.32,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.1,"restarts":0,"service":"harvester","state":"running","uptime_s":2329},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":38522},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.3,"restarts":3,"service":"lab-sync","state":"running","uptime_s":38525},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":581.7,"restarts":3,"service":"research","state":"running","uptime_s":38457},{"commit":"a21d6984b525","cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":164.7,"restarts":0,"service":"trader","state":"running","uptime_s":40455}],"cron":{"lab_ops":{"at":"2026-10-16T22:52:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T22:50:01+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-16T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T22:52:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T22:52:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
