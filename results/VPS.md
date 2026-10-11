# VPS · 2026-10-11 17:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10m · restarts 10 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 22h 28m · restarts 0 · CPU 9.1% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 22h 28m · restarts 0 · CPU 0.0% · mem 34 MiB of 320 MiB (11%)
- **harvester** running · up 8h 30m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 10m · restarts 4 · CPU 0.9% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 11m · restarts 10 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **research** running · up 10m · restarts 10 · CPU 0.6% · mem 90 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 38m · restarts 0 · CPU 3.3% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 3.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.0 of 95.8 GB used

## Checkout
- main @ c623ad4 (code 40e8acf) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-11 17:45 UTC (0m ago) · HEAD last moved 10-11 17:35 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 40e8acf · dashboard 7d3ab9f · lab-api 40e8acf · lab-sync 40e8acf · research 40e8acf · trader d7b5888 · main's code 40e8acf

## Cron
- lab_ops: last 10-11 17:44 UTC (2m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 17:45 UTC (0m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-11 17:07 UTC (38m ago), exit 0, 49.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 17:45 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader db65346d838a · Lab db65346d838a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 17:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-11 14:14:48 UTC (1×): `2026-10-11 14:14:48.692 UTC [49366] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-11T17:46:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"40e8acf","commit":"c623ad4","head_moved":"2026-10-11T17:35:06+00:00","last_fetch":"2026-10-11T17:45:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"40e8acf","dashboard":"7d3ab9f","lab-api":"40e8acf","lab-sync":"40e8acf","research":"40e8acf","trader":"d7b5888"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":614},{"commit":null,"cpu_pct":9.12,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":80892},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.9,"restarts":0,"service":"db","state":"running","uptime_s":80905},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":30620},{"commit":null,"cpu_pct":0.9,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":4,"service":"lab-api","state":"running","uptime_s":632},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":61.9,"restarts":10,"service":"lab-sync","state":"running","uptime_s":664},{"commit":null,"cpu_pct":0.58,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":90.5,"restarts":10,"service":"research","state":"running","uptime_s":608},{"commit":"d7b58880b27f","cpu_pct":3.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.4,"restarts":0,"service":"trader","state":"running","uptime_s":2291}],"cron":{"lab_ops":{"at":"2026-10-11T17:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T17:45:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-11T17:07:51+00:00","exit":0,"seconds":49.3}},"disk":{"data_gb":3.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.0},"errors":{"tradelab-db":{"count":1,"last":"2026-10-11 14:14:48","line":"2026-10-11 14:14:48.692 UTC [49366] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T17:45:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"db65346d838a","bundle_pending":null,"lab_bundle":"db65346d838a","last_ok":"2026-10-11T17:45:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
