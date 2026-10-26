# VPS · 2026-10-26 11:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 55m · restarts 13 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 7d 19h · restarts 0 · CPU 5.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 56m · restarts 35 · CPU 0.2% · mem 67 MiB of 192 MiB (35%)
- **db** running (healthy) · up 7d 19h · restarts 0 · CPU 1.3% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 30m · restarts 111 · CPU 4.5% · mem 506 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 56m · restarts 13 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 56m · restarts 13 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 55m · restarts 13 · CPU 0.0% · mem 224 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 4d 1h · restarts 0 · CPU 2.9% · mem 218 MiB of 512 MiB (42%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ e5b389b (code b8b04b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 11:25 UTC (0m ago) · HEAD last moved 10-26 11:17 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 11:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 11:25 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-26 11:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 11:25 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 11:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T11:26:06+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b8b04b4","commit":"e5b389b","head_moved":"2026-10-26T11:17:24+00:00","last_fetch":"2026-10-26T11:25:54+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":3312},{"commit":null,"cpu_pct":5.92,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":673242},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.0,"restarts":35,"service":"dashboard","state":"running","uptime_s":3386},{"commit":null,"cpu_pct":1.29,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.4,"restarts":0,"service":"db","state":"running","uptime_s":673242},{"commit":null,"cpu_pct":4.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":506.1,"restarts":111,"service":"harvester","state":"running","uptime_s":1835},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":3377},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":115.1,"restarts":13,"service":"lab-sync","state":"running","uptime_s":3410},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":224.3,"restarts":13,"service":"research","state":"running","uptime_s":3355},{"commit":"efc9857b8379","cpu_pct":2.89,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":217.6,"restarts":0,"service":"trader","state":"running","uptime_s":349458}],"cron":{"lab_ops":{"at":"2026-10-26T11:25:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T11:25:04+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-26T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T11:26:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T11:25:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
