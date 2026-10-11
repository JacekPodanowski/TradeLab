# VPS · 2026-10-11 17:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 9 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 21h 48m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 21h 48m · restarts 0 · CPU 2.6% · mem 37 MiB of 320 MiB (11%)
- **harvester** running · up 7h 50m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 6m · restarts 3 · CPU 0.2% · mem 77 MiB of 256 MiB (30%)
- **lab-sync** running · up 7m · restarts 9 · CPU 0.0% · mem 60 MiB of 256 MiB (24%)
- **research** running · up 6m · restarts 9 · CPU 0.2% · mem 90 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 4h 42m · restarts 0 · CPU 0.4% · mem 69 MiB of 256 MiB (27%)

## Disk
- data/: 3.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 18.8 of 95.8 GB used

## Checkout
- main @ fea68d7 (code 2e30499) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-11 17:05 UTC (0m ago) · HEAD last moved 10-11 16:59 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 2e30499 · dashboard 7d3ab9f · lab-api 2e30499 · lab-sync 2e30499 · research 2e30499 · trader ebb1d28 · main's code 2e30499

## Cron
- lab_ops: last 10-11 17:04 UTC (2m ago), exit 0, 0.8 s
- lab_watchdog: last 10-11 17:05 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: no record yet

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 17:05 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 42dab7a103b7 · Lab 42dab7a103b7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 17:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-11 14:14:48 UTC (1×): `2026-10-11 14:14:48.692 UTC [49366] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-11T17:06:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2e30499","commit":"fea68d7","head_moved":"2026-10-11T16:59:05+00:00","last_fetch":"2026-10-11T17:05:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2e30499","dashboard":"7d3ab9f","lab-api":"2e30499","lab-sync":"2e30499","research":"2e30499","trader":"ebb1d28"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":9,"service":"analyzer","state":"running","uptime_s":316},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":78491},{"commit":null,"cpu_pct":2.61,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":36.6,"restarts":0,"service":"db","state":"running","uptime_s":78504},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":28220},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":396},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":60.5,"restarts":9,"service":"lab-sync","state":"running","uptime_s":421},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":90.0,"restarts":9,"service":"research","state":"running","uptime_s":364},{"commit":"ebb1d28ef0ea","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.3,"restarts":0,"service":"trader","state":"running","uptime_s":16937}],"cron":{"lab_ops":{"at":"2026-10-11T17:04:02+00:00","exit":0,"seconds":0.8},"lab_watchdog":{"at":"2026-10-11T17:05:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":null},"disk":{"data_gb":3.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":18.8},"errors":{"tradelab-db":{"count":1,"last":"2026-10-11 14:14:48","line":"2026-10-11 14:14:48.692 UTC [49366] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T17:05:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"42dab7a103b7","bundle_pending":null,"lab_bundle":"42dab7a103b7","last_ok":"2026-10-11T17:05:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
