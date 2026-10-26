# VPS · 2026-10-26 13:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 45m · restarts 13 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 46m · restarts 35 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 17m · restarts 114 · CPU 0.0% · mem 12 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 2h 46m · restarts 13 · CPU 3.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 46m · restarts 13 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 2h 45m · restarts 13 · CPU 105.4% · mem 264 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 4d 2h · restarts 0 · CPU 4.4% · mem 220 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.2 of 95.8 GB used

## Checkout
- main @ 5d05770 (code b8b04b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 13:16 UTC (0m ago) · HEAD last moved 10-26 13:07 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 13:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 13:15 UTC (0m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-26 13:07 UTC (8m ago), exit 0, 5.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 13:15 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 13:14 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T13:16:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b8b04b4","commit":"5d05770","head_moved":"2026-10-26T13:07:31+00:00","last_fetch":"2026-10-26T13:16:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":9908},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":679839},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":35,"service":"dashboard","state":"running","uptime_s":9983},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.0,"restarts":0,"service":"db","state":"running","uptime_s":679839},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.4,"restarts":114,"service":"harvester","state":"running","uptime_s":1035},{"commit":null,"cpu_pct":3.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":9973},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.3,"restarts":13,"service":"lab-sync","state":"running","uptime_s":10006},{"commit":null,"cpu_pct":105.38,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":264.5,"restarts":13,"service":"research","state":"running","uptime_s":9952},{"commit":"efc9857b8379","cpu_pct":4.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.8,"restarts":0,"service":"trader","state":"running","uptime_s":356054}],"cron":{"lab_ops":{"at":"2026-10-26T13:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T13:15:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-26T13:07:06+00:00","exit":0,"seconds":5.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.2},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T13:14:14+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T13:15:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
