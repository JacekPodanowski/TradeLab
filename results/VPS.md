# VPS · 2026-10-11 17:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 31m · restarts 9 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 22h 14m · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 22h 14m · restarts 0 · CPU 0.0% · mem 34 MiB of 320 MiB (10%)
- **harvester** running · up 8h 16m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 32m · restarts 3 · CPU 0.2% · mem 102 MiB of 256 MiB (40%)
- **lab-sync** running · up 33m · restarts 9 · CPU 0.0% · mem 78 MiB of 256 MiB (31%)
- **research** running · up 32m · restarts 9 · CPU 0.0% · mem 204 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 24m · restarts 0 · CPU 0.5% · mem 73 MiB of 256 MiB (29%)

## Disk
- data/: 3.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.0 of 95.8 GB used

## Checkout
- main @ 5e85401 (code 2e30499) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-11 17:31 UTC (0m ago) · HEAD last moved 10-11 17:29 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer 2e30499 · dashboard 7d3ab9f · lab-api 2e30499 · lab-sync 2e30499 · research 2e30499 · trader d7b5888 · main's code 2e30499

## Cron
- lab_ops: last 10-11 17:30 UTC (2m ago), exit 0, 0.0 s
- lab_watchdog: last 10-11 17:30 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-11 17:07 UTC (24m ago), exit 0, 49.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 17:31 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader db65346d838a · Lab db65346d838a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 17:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-11 14:14:48 UTC (1×): `2026-10-11 14:14:48.692 UTC [49366] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-11T17:32:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2e30499","commit":"5e85401","head_moved":"2026-10-11T17:29:48+00:00","last_fetch":"2026-10-11T17:31:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2e30499","dashboard":"7d3ab9f","lab-api":"2e30499","lab-sync":"2e30499","research":"2e30499","trader":"d7b5888"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":9,"service":"analyzer","state":"running","uptime_s":1876},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":80051},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.6,"restarts":0,"service":"db","state":"running","uptime_s":80064},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":29780},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":101.7,"restarts":3,"service":"lab-api","state":"running","uptime_s":1956},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":78.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":1981},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":204.5,"restarts":9,"service":"research","state":"running","uptime_s":1924},{"commit":"d7b58880b27f","cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.2,"restarts":0,"service":"trader","state":"running","uptime_s":1451}],"cron":{"lab_ops":{"at":"2026-10-11T17:30:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-11T17:30:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-11T17:07:51+00:00","exit":0,"seconds":49.3}},"disk":{"data_gb":3.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.0},"errors":{"tradelab-db":{"count":1,"last":"2026-10-11 14:14:48","line":"2026-10-11 14:14:48.692 UTC [49366] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T17:31:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"db65346d838a","bundle_pending":null,"lab_bundle":"db65346d838a","last_ok":"2026-10-11T17:31:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
