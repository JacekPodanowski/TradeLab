# VPS · 2026-10-26 13:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21m · restarts 0 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 21h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 19m · restarts 35 · CPU 0.3% · mem 66 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 21h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 8m · restarts 115 · CPU 9.1% · mem 410 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 21m · restarts 0 · CPU 2.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 21m · restarts 0 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 21m · restarts 0 · CPU 105.6% · mem 435 MiB of 4096 MiB (11%)
- **trader** running (healthy) · up 21m · restarts 0 · CPU 11.6% · mem 85 MiB of 512 MiB (17%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.3 of 95.8 GB used

## Checkout
- main @ 207985e (code b8b04b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 13:49 UTC (-1m ago) · HEAD last moved 10-26 13:43 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 13:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 13:45 UTC (3m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-26 13:07 UTC (41m ago), exit 0, 5.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 13:48 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 13:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T13:49:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b8b04b4","commit":"207985e","head_moved":"2026-10-26T13:43:45+00:00","last_fetch":"2026-10-26T13:49:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":1286},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":681820},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.1,"restarts":35,"service":"dashboard","state":"running","uptime_s":11964},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.5,"restarts":0,"service":"db","state":"running","uptime_s":681820},{"commit":null,"cpu_pct":9.13,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":409.5,"restarts":115,"service":"harvester","state":"running","uptime_s":491},{"commit":null,"cpu_pct":2.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":1286},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":1286},{"commit":null,"cpu_pct":105.62,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":435.4,"restarts":0,"service":"research","state":"running","uptime_s":1286},{"commit":"efc9857b8379","cpu_pct":11.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":85.3,"restarts":0,"service":"trader","state":"running","uptime_s":1286}],"cron":{"lab_ops":{"at":"2026-10-26T13:48:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T13:45:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-26T13:07:06+00:00","exit":0,"seconds":5.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.3},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T13:48:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T13:48:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
