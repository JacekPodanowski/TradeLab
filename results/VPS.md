# VPS · 2026-10-16 23:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 51m · restarts 3 · CPU 0.0% · mem 154 MiB of 1536 MiB (10%)
- **autoheal** running (healthy) · up 6d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 3h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 49m · restarts 0 · CPU 1.8% · mem 390 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10h 53m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 53m · restarts 3 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 10h 51m · restarts 3 · CPU 0.0% · mem 581 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 11h 25m · restarts 0 · CPU 0.9% · mem 165 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ badeaa0 (code 2dfbc32) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 23:03 UTC (0m ago) · HEAD last moved 10-16 22:57 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 23:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 23:00 UTC (3m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-16 22:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 23:03 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 23:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T23:04:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2dfbc32","commit":"badeaa0","head_moved":"2026-10-16T22:57:10+00:00","last_fetch":"2026-10-16T23:03:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":154.5,"restarts":3,"service":"analyzer","state":"running","uptime_s":39113},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":531971},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":445958},{"commit":null,"cpu_pct":1.78,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.3,"restarts":0,"service":"harvester","state":"running","uptime_s":2989},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":39183},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.5,"restarts":3,"service":"lab-sync","state":"running","uptime_s":39185},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":580.7,"restarts":3,"service":"research","state":"running","uptime_s":39117},{"commit":"a21d6984b525","cpu_pct":0.88,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":164.7,"restarts":0,"service":"trader","state":"running","uptime_s":41116}],"cron":{"lab_ops":{"at":"2026-10-16T23:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T23:00:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-16T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T23:03:31+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T23:03:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
