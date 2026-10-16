# VPS · 2026-10-16 18:19 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 6m · restarts 3 · CPU 0.0% · mem 119 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 5d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 23h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 1m · restarts 4 · CPU 10.9% · mem 398 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 6h 8m · restarts 3 · CPU 0.9% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 6h 8m · restarts 3 · CPU 100.3% · mem 104 MiB of 256 MiB (40%)
- **research** running · up 6h 6m · restarts 3 · CPU 0.0% · mem 592 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 6h 40m · restarts 0 · CPU 0.9% · mem 163 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ f729280 (code 2dfbc32) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 18:18 UTC (0m ago) · HEAD last moved 10-16 18:13 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 18:18 UTC (1m ago), exit 0, 0.9 s
- lab_watchdog: last 10-16 18:15 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-16 18:07 UTC (11m ago), exit 0, 4.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 18:19 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 18:18 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T18:19:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2dfbc32","commit":"f729280","head_moved":"2026-10-16T18:13:50+00:00","last_fetch":"2026-10-16T18:18:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":119.4,"restarts":3,"service":"analyzer","state":"running","uptime_s":22014},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":514872},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":428858},{"commit":null,"cpu_pct":10.91,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":398.4,"restarts":4,"service":"harvester","state":"running","uptime_s":3684},{"commit":null,"cpu_pct":0.95,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":3,"service":"lab-api","state":"running","uptime_s":22083},{"commit":null,"cpu_pct":100.32,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.6,"restarts":3,"service":"lab-sync","state":"running","uptime_s":22086},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":591.9,"restarts":3,"service":"research","state":"running","uptime_s":22018},{"commit":"a21d6984b525","cpu_pct":0.9,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":163.4,"restarts":0,"service":"trader","state":"running","uptime_s":24016}],"cron":{"lab_ops":{"at":"2026-10-16T18:18:02+00:00","exit":0,"seconds":0.9},"lab_watchdog":{"at":"2026-10-16T18:15:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-16T18:07:06+00:00","exit":0,"seconds":4.2}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T18:18:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T18:19:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
