# VPS · 2026-10-17 03:19 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 48m · restarts 5 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 3h 3m · restarts 1 · CPU 100.6% · mem 486 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 1h 49m · restarts 5 · CPU 1.1% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 49m · restarts 5 · CPU 22.3% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 1h 48m · restarts 5 · CPU 116.9% · mem 2737 MiB of 4608 MiB (59%)
- **trader** running (healthy) · up 15h 40m · restarts 0 · CPU 2.2% · mem 194 MiB of 256 MiB (76%)

## Disk
- data/: 5.81 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 3c688f8 (code 3d1c81f) · behind main 0 (as of the last fetch) · 17 changed tracked file(s)
- last fetch 10-17 03:18 UTC (0m ago) · HEAD last moved 10-17 03:04 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 03:18 UTC (0m ago), exit 0, 2.6 s
- lab_watchdog: last 10-17 03:15 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-17 03:07 UTC (11m ago), exit 0, 3.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 03:19 UTC (-1m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 451b05ff0ba5 · Lab 451b05ff0ba5 · the same

## Research
- ON (default: default on) · queue 172 task(s), about 0.1 h · status 10-17 03:18 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T03:19:01+00:00","checkout":{"behind":0,"branch":"main","changed":17,"code_commit":"3d1c81f","commit":"3c688f8","head_moved":"2026-10-17T03:04:28+00:00","last_fetch":"2026-10-17T03:18:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":6490},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":547271},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":461257},{"commit":null,"cpu_pct":100.59,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":485.6,"restarts":1,"service":"harvester","state":"running","uptime_s":11024},{"commit":null,"cpu_pct":1.1,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":6555},{"commit":null,"cpu_pct":22.28,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.1,"restarts":5,"service":"lab-sync","state":"running","uptime_s":6571},{"commit":null,"cpu_pct":116.93,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2737.2,"restarts":5,"service":"research","state":"running","uptime_s":6517},{"commit":"a21d6984b525","cpu_pct":2.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":194.1,"restarts":0,"service":"trader","state":"running","uptime_s":56415}],"cron":{"lab_ops":{"at":"2026-10-17T03:18:05+00:00","exit":0,"seconds":2.6},"lab_watchdog":{"at":"2026-10-17T03:15:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-17T03:07:04+00:00","exit":0,"seconds":3.1}},"disk":{"data_gb":5.81,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":172,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T03:18:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"451b05ff0ba5","bundle_pending":null,"lab_bundle":"451b05ff0ba5","last_ok":"2026-10-17T03:19:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
