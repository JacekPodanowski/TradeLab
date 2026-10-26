# VPS · 2026-10-26 14:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 54m · restarts 0 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 52m · restarts 35 · CPU 0.5% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 21h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 0m · restarts 116 · CPU 291.1% · mem 398 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 54m · restarts 0 · CPU 21.6% · mem 71 MiB of 192 MiB (37%)
- **lab-sync** running · up 54m · restarts 0 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 54m · restarts 0 · CPU 0.0% · mem 203 MiB of 4096 MiB (5%)
- **trader** running (healthy) · up 54m · restarts 0 · CPU 8.1% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.3 of 95.8 GB used

## Checkout
- main @ 64b5562 (code b8b04b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 14:21 UTC (0m ago) · HEAD last moved 10-26 14:15 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 14:21 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 14:20 UTC (1m ago), exit 0, 4.0 s
- trader_autodeploy: last 10-26 14:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 14:21 UTC (1m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 14:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T14:22:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b8b04b4","commit":"64b5562","head_moved":"2026-10-26T14:15:42+00:00","last_fetch":"2026-10-26T14:21:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":3267},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":683801},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":35,"service":"dashboard","state":"running","uptime_s":13945},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.5,"restarts":0,"service":"db","state":"running","uptime_s":683801},{"commit":null,"cpu_pct":291.14,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":397.5,"restarts":116,"service":"harvester","state":"running","uptime_s":7},{"commit":null,"cpu_pct":21.62,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":71.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":3267},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.3,"restarts":0,"service":"lab-sync","state":"running","uptime_s":3267},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":203.3,"restarts":0,"service":"research","state":"running","uptime_s":3267},{"commit":"efc9857b8379","cpu_pct":8.1,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.9,"restarts":0,"service":"trader","state":"running","uptime_s":3267}],"cron":{"lab_ops":{"at":"2026-10-26T14:21:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T14:20:06+00:00","exit":0,"seconds":4.0},"trader_autodeploy":{"at":"2026-10-26T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.3},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T14:22:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T14:21:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
