# VPS · 2026-10-26 14:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 5m · restarts 0 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 3m · restarts 35 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 22h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 11m · restarts 116 · CPU 3.7% · mem 381 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 5m · restarts 0 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 5m · restarts 0 · CPU 0.0% · mem 139 MiB of 256 MiB (54%)
- **research** running · up 1h 5m · restarts 0 · CPU 0.0% · mem 206 MiB of 4096 MiB (5%)
- **trader** running (healthy) · up 1h 5m · restarts 0 · CPU 4.7% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.3 of 95.8 GB used

## Checkout
- main @ 73ab430 (code b8b04b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 14:32 UTC (0m ago) · HEAD last moved 10-26 14:30 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 14:32 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-26 14:30 UTC (2m ago), exit 0, 7.4 s
- trader_autodeploy: last 10-26 14:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 14:32 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 14:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T14:33:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b8b04b4","commit":"73ab430","head_moved":"2026-10-26T14:30:49+00:00","last_fetch":"2026-10-26T14:32:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":3926},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":684460},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":35,"service":"dashboard","state":"running","uptime_s":14604},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.5,"restarts":0,"service":"db","state":"running","uptime_s":684460},{"commit":null,"cpu_pct":3.71,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.9,"restarts":116,"service":"harvester","state":"running","uptime_s":666},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":3926},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":139.3,"restarts":0,"service":"lab-sync","state":"running","uptime_s":3926},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":206.4,"restarts":0,"service":"research","state":"running","uptime_s":3926},{"commit":"efc9857b8379","cpu_pct":4.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.6,"restarts":0,"service":"trader","state":"running","uptime_s":3926}],"cron":{"lab_ops":{"at":"2026-10-26T14:32:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-26T14:30:09+00:00","exit":0,"seconds":7.4},"trader_autodeploy":{"at":"2026-10-26T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.3},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T14:32:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T14:32:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
