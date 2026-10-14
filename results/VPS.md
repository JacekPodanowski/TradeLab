# VPS · 2026-10-14 23:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 24 · CPU 73.4% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 3h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 40m · restarts 0 · CPU 3.7% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 9h 19m · restarts 28 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 9h 20m · restarts 34 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 9h 19m · restarts 35 · CPU 0.1% · mem 1761 MiB of 5632 MiB (31%)
- **trader** running (healthy) · up 19h 55m · restarts 0 · CPU 1.8% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 2aae197 (code 7397f8a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 23:03 UTC (0m ago) · HEAD last moved 10-14 22:52 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 23:03 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-14 23:00 UTC (3m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-14 22:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 23:03 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 23:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T23:04:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7397f8a","commit":"2aae197","head_moved":"2026-10-14T22:52:26+00:00","last_fetch":"2026-10-14T23:03:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":73.39,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":768.0,"restarts":24,"service":"analyzer","state":"running","uptime_s":79},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":359172},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.0,"restarts":0,"service":"db","state":"running","uptime_s":273159},{"commit":null,"cpu_pct":3.68,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.7,"restarts":0,"service":"harvester","state":"running","uptime_s":2450},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":28,"service":"lab-api","state":"running","uptime_s":33578},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.6,"restarts":34,"service":"lab-sync","state":"running","uptime_s":33617},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1761.3,"restarts":35,"service":"research","state":"running","uptime_s":33562},{"commit":"a21d6984b525","cpu_pct":1.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.4,"restarts":0,"service":"trader","state":"running","uptime_s":71741}],"cron":{"lab_ops":{"at":"2026-10-14T23:03:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-14T23:00:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-14T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T23:04:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T23:03:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
