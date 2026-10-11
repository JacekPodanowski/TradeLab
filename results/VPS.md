# VPS · 2026-10-11 16:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 43m · restarts 7 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 21h 36m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 21h 36m · restarts 0 · CPU 0.0% · mem 34 MiB of 320 MiB (11%)
- **harvester** running · up 7h 38m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 43m · restarts 1 · CPU 0.4% · mem 82 MiB of 256 MiB (32%)
- **lab-sync** running · up 0m · restarts 8 · CPU 0.0% · mem 61 MiB of 256 MiB (24%)
- **research** running · up 44m · restarts 7 · CPU 0.0% · mem 108 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 4h 30m · restarts 0 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)

## Disk
- data/: 3.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 18.8 of 95.8 GB used

## Checkout
- main @ 00381ea (code 9f09528) · behind main 0 (as of the last fetch) · 0 changed tracked file(s)
- last fetch 10-11 16:53 UTC (0m ago) · HEAD last moved 10-11 16:53 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer e472b86 · dashboard 7d3ab9f · lab-api e472b86 · lab-sync 9f09528 · research e472b86 · trader ebb1d28 · main's code 9f09528

## Cron
- lab_ops: no record yet
- lab_watchdog: no record yet
- trader_autodeploy: no record yet

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 16:53 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 748e56edc9af · Lab 748e56edc9af · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 16:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-11 14:14:48 UTC (1×): `2026-10-11 14:14:48.692 UTC [49366] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-11T16:54:01+00:00","checkout":{"behind":0,"branch":"main","changed":0,"code_commit":"9f09528","commit":"00381ea","head_moved":"2026-10-11T16:53:54+00:00","last_fetch":"2026-10-11T16:53:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"e472b86","dashboard":"7d3ab9f","lab-api":"e472b86","lab-sync":"9f09528","research":"e472b86","trader":"ebb1d28"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":7,"service":"analyzer","state":"running","uptime_s":2601},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":77771},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.8,"restarts":0,"service":"db","state":"running","uptime_s":77784},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":27499},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":81.7,"restarts":1,"service":"lab-api","state":"running","uptime_s":2623},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":60.8,"restarts":8,"service":"lab-sync","state":"running","uptime_s":12},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":107.8,"restarts":7,"service":"research","state":"running","uptime_s":2644},{"commit":"ebb1d28ef0ea","cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.2,"restarts":0,"service":"trader","state":"running","uptime_s":16217}],"cron":{"lab_ops":null,"lab_watchdog":null,"trader_autodeploy":null},"disk":{"data_gb":3.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":18.8},"errors":{"tradelab-db":{"count":1,"last":"2026-10-11 14:14:48","line":"2026-10-11 14:14:48.692 UTC [49366] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T16:53:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"748e56edc9af","bundle_pending":null,"lab_bundle":"748e56edc9af","last_ok":"2026-10-11T16:53:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
