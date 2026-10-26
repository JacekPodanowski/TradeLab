# VPS · 2026-10-26 15:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 16m · restarts 1 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 16m · restarts 36 · CPU 0.2% · mem 71 MiB of 192 MiB (37%)
- **db** running (healthy) · up 7d 23h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 14m · restarts 118 · CPU 4.2% · mem 379 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 16m · restarts 1 · CPU 0.3% · mem 62 MiB of 192 MiB (33%)
- **lab-sync** running · up 1h 16m · restarts 1 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 1h 16m · restarts 1 · CPU 0.0% · mem 220 MiB of 4096 MiB (5%)
- **trader** running (healthy) · up 2h 31m · restarts 0 · CPU 3.8% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.2 of 95.8 GB used

## Checkout
- main @ 5d585c8 (code 2cb4fcf) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 15:58 UTC (0m ago) · HEAD last moved 10-26 15:46 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 2cb4fcf · dashboard 2cb4fcf · lab-api 2cb4fcf · lab-sync 2cb4fcf · research 2cb4fcf · trader efc9857 · main's code 2cb4fcf

## Cron
- lab_ops: last 10-26 15:58 UTC (0m ago), exit 0, 2.2 s
- lab_watchdog: last 10-26 15:55 UTC (3m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-26 15:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 15:58 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 15:58 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T15:59:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2cb4fcf","commit":"5d585c8","head_moved":"2026-10-26T15:46:50+00:00","last_fetch":"2026-10-26T15:58:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2cb4fcf","dashboard":"2cb4fcf","lab-api":"2cb4fcf","lab-sync":"2cb4fcf","research":"2cb4fcf","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.4,"restarts":1,"service":"analyzer","state":"running","uptime_s":4577},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":689618},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":70.6,"restarts":36,"service":"dashboard","state":"running","uptime_s":4563},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.4,"restarts":0,"service":"db","state":"running","uptime_s":689618},{"commit":null,"cpu_pct":4.2,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":379.0,"restarts":118,"service":"harvester","state":"running","uptime_s":888},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":4572},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":115.9,"restarts":1,"service":"lab-sync","state":"running","uptime_s":4584},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":219.9,"restarts":1,"service":"research","state":"running","uptime_s":4571},{"commit":"efc9857b8379","cpu_pct":3.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.9,"restarts":0,"service":"trader","state":"running","uptime_s":9084}],"cron":{"lab_ops":{"at":"2026-10-26T15:58:03+00:00","exit":0,"seconds":2.2},"lab_watchdog":{"at":"2026-10-26T15:55:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-26T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.2},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T15:58:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T15:58:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
