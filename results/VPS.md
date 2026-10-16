# VPS · 2026-10-16 13:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 58m · restarts 3 · CPU 0.0% · mem 51 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 17h · restarts 0 · CPU 6.3% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 4d 17h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 55m · restarts 1 · CPU 3.8% · mem 385 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 1h 0m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 0m · restarts 3 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 58m · restarts 3 · CPU 221.8% · mem 2353 MiB of 4608 MiB (51%)
- **trader** running (healthy) · up 1h 32m · restarts 0 · CPU 1.0% · mem 168 MiB of 256 MiB (66%)

## Disk
- data/: 5.72 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ ca7855e (code 2dfbc32) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 13:11 UTC (0m ago) · HEAD last moved 10-16 12:58 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 13:10 UTC (0m ago), exit 0, 1.4 s
- lab_watchdog: last 10-16 13:10 UTC (0m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-16 13:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 13:10 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 155 task(s), about 0.1 h · status 10-16 13:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T13:11:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2dfbc32","commit":"ca7855e","head_moved":"2026-10-16T12:58:23+00:00","last_fetch":"2026-10-16T13:11:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":51.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":3533},{"commit":null,"cpu_pct":6.3,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":496391},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.1,"restarts":0,"service":"db","state":"running","uptime_s":410378},{"commit":null,"cpu_pct":3.76,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.4,"restarts":1,"service":"harvester","state":"running","uptime_s":6940},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":3603},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.3,"restarts":3,"service":"lab-sync","state":"running","uptime_s":3605},{"commit":null,"cpu_pct":221.84,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2353.2,"restarts":3,"service":"research","state":"running","uptime_s":3537},{"commit":"a21d6984b525","cpu_pct":0.98,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":167.7,"restarts":0,"service":"trader","state":"running","uptime_s":5536}],"cron":{"lab_ops":{"at":"2026-10-16T13:10:03+00:00","exit":0,"seconds":1.4},"lab_watchdog":{"at":"2026-10-16T13:10:06+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-16T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.72,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":155,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T13:10:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T13:10:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
