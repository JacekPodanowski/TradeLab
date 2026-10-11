# VPS · 2026-10-11 18:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 22m · restarts 10 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 23h 40m · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 23h 40m · restarts 0 · CPU 0.0% · mem 34 MiB of 320 MiB (11%)
- **harvester** running · up 9h 42m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 22m · restarts 4 · CPU 53.0% · mem 79 MiB of 256 MiB (31%)
- **lab-sync** running · up 1h 23m · restarts 10 · CPU 0.0% · mem 86 MiB of 256 MiB (33%)
- **research** running · up 1h 22m · restarts 10 · CPU 0.2% · mem 119 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 49m · restarts 0 · CPU 0.3% · mem 56 MiB of 256 MiB (22%)

## Disk
- data/: 3.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.2 of 95.8 GB used

## Checkout
- main @ 7d3c955 (code 40e8acf) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-11 18:57 UTC (0m ago) · HEAD last moved 10-11 18:52 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 40e8acf · dashboard 7d3ab9f · lab-api 40e8acf · lab-sync 40e8acf · research 40e8acf · trader b62f120 · main's code 40e8acf

## Cron
- lab_ops: last 10-11 18:56 UTC (2m ago), exit 0, 0.2 s
- lab_watchdog: last 10-11 18:55 UTC (2m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-11 18:08 UTC (49m ago), exit 0, 64.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 18:57 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader db65346d838a · Lab db65346d838a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 18:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-11 14:14:48 UTC (1×): `2026-10-11 14:14:48.692 UTC [49366] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-11T18:58:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"40e8acf","commit":"7d3c955","head_moved":"2026-10-11T18:52:05+00:00","last_fetch":"2026-10-11T18:57:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"40e8acf","dashboard":"7d3ab9f","lab-api":"40e8acf","lab-sync":"40e8acf","research":"40e8acf","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":4934},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":85212},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.8,"restarts":0,"service":"db","state":"running","uptime_s":85225},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":34940},{"commit":null,"cpu_pct":52.96,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":79.2,"restarts":4,"service":"lab-api","state":"running","uptime_s":4952},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.5,"restarts":10,"service":"lab-sync","state":"running","uptime_s":4984},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":118.9,"restarts":10,"service":"research","state":"running","uptime_s":4928},{"commit":"b62f12030ea2","cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":56.5,"restarts":0,"service":"trader","state":"running","uptime_s":2998}],"cron":{"lab_ops":{"at":"2026-10-11T18:56:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-11T18:55:04+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-11T18:08:05+00:00","exit":0,"seconds":64.5}},"disk":{"data_gb":3.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.2},"errors":{"tradelab-db":{"count":1,"last":"2026-10-11 14:14:48","line":"2026-10-11 14:14:48.692 UTC [49366] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T18:57:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"db65346d838a","bundle_pending":null,"lab_bundle":"db65346d838a","last_ok":"2026-10-11T18:57:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
