# VPS · 2026-10-16 22:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 7m · restarts 3 · CPU 0.0% · mem 154 MiB of 1536 MiB (10%)
- **autoheal** running (healthy) · up 6d 3h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 3h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 5m · restarts 0 · CPU 2.9% · mem 392 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10h 9m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 9m · restarts 3 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 10h 7m · restarts 3 · CPU 0.0% · mem 581 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 10h 41m · restarts 0 · CPU 2.8% · mem 165 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ d9afb6e (code 2dfbc32) · behind main 0 (as of the last fetch) · 25 changed tracked file(s)
- last fetch 10-16 22:19 UTC (0m ago) · HEAD last moved 10-16 22:14 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 22:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 22:20 UTC (-1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-16 22:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 22:19 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 22:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T22:20:01+00:00","checkout":{"behind":0,"branch":"main","changed":25,"code_commit":"2dfbc32","commit":"d9afb6e","head_moved":"2026-10-16T22:14:22+00:00","last_fetch":"2026-10-16T22:19:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":154.5,"restarts":3,"service":"analyzer","state":"running","uptime_s":36473},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":529331},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":443318},{"commit":null,"cpu_pct":2.89,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":391.5,"restarts":0,"service":"harvester","state":"running","uptime_s":349},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":36543},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":36546},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":580.9,"restarts":3,"service":"research","state":"running","uptime_s":36478},{"commit":"a21d6984b525","cpu_pct":2.75,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":164.6,"restarts":0,"service":"trader","state":"running","uptime_s":38476}],"cron":{"lab_ops":{"at":"2026-10-16T22:19:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T22:20:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-16T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T22:19:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T22:19:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
