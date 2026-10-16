# VPS · 2026-10-16 23:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 43m · restarts 3 · CPU 0.0% · mem 160 MiB of 1536 MiB (10%)
- **autoheal** running (healthy) · up 6d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 4h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 41m · restarts 0 · CPU 5.5% · mem 382 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 11h 45m · restarts 3 · CPU 4.7% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 11h 45m · restarts 3 · CPU 0.1% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 11h 43m · restarts 3 · CPU 102.1% · mem 586 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 12h 17m · restarts 0 · CPU 2.0% · mem 162 MiB of 256 MiB (63%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 1cb8172 (code 2dfbc32) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 23:55 UTC (0m ago) · HEAD last moved 10-16 23:44 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 23:55 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 23:55 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-16 23:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 23:55 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 502dfa1e11d5 · Lab 502dfa1e11d5 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 23:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T23:56:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2dfbc32","commit":"1cb8172","head_moved":"2026-10-16T23:44:18+00:00","last_fetch":"2026-10-16T23:55:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":159.9,"restarts":3,"service":"analyzer","state":"running","uptime_s":42235},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":535093},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.3,"restarts":0,"service":"db","state":"running","uptime_s":449079},{"commit":null,"cpu_pct":5.54,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":381.9,"restarts":0,"service":"harvester","state":"running","uptime_s":6111},{"commit":null,"cpu_pct":4.74,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":42305},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":42307},{"commit":null,"cpu_pct":102.08,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":585.9,"restarts":3,"service":"research","state":"running","uptime_s":42239},{"commit":"a21d6984b525","cpu_pct":2.01,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":162.1,"restarts":0,"service":"trader","state":"running","uptime_s":44237}],"cron":{"lab_ops":{"at":"2026-10-16T23:55:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T23:55:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-16T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T23:55:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"502dfa1e11d5","bundle_pending":null,"lab_bundle":"502dfa1e11d5","last_ok":"2026-10-16T23:55:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
