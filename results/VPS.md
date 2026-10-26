# VPS · 2026-10-26 17:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 21m · restarts 1 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 21m · restarts 36 · CPU 0.4% · mem 69 MiB of 192 MiB (36%)
- **db** running (healthy) · up 8d 0h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 38m · restarts 119 · CPU 6.7% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 21m · restarts 1 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 2h 21m · restarts 1 · CPU 0.0% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 2h 21m · restarts 1 · CPU 0.0% · mem 238 MiB of 4096 MiB (6%)
- **trader** running (healthy) · up 3h 36m · restarts 0 · CPU 2.1% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.2 of 95.8 GB used

## Checkout
- main @ eb09895 (code 2cb4fcf) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-26 17:03 UTC (0m ago) · HEAD last moved 10-26 16:50 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 2cb4fcf · dashboard 2cb4fcf · lab-api 2cb4fcf · lab-sync 2cb4fcf · research 2cb4fcf · trader efc9857 · main's code 2cb4fcf

## Cron
- lab_ops: last 10-26 17:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 17:00 UTC (4m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-26 16:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 17:03 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 17:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T17:04:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2cb4fcf","commit":"eb09895","head_moved":"2026-10-26T16:50:34+00:00","last_fetch":"2026-10-26T17:03:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2cb4fcf","dashboard":"2cb4fcf","lab-api":"2cb4fcf","lab-sync":"2cb4fcf","research":"2cb4fcf","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.1,"restarts":1,"service":"analyzer","state":"running","uptime_s":8480},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":693521},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":69.4,"restarts":36,"service":"dashboard","state":"running","uptime_s":8465},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.4,"restarts":0,"service":"db","state":"running","uptime_s":693521},{"commit":null,"cpu_pct":6.65,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.8,"restarts":119,"service":"harvester","state":"running","uptime_s":2326},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.7,"restarts":1,"service":"lab-api","state":"running","uptime_s":8475},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.1,"restarts":1,"service":"lab-sync","state":"running","uptime_s":8487},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":238.1,"restarts":1,"service":"research","state":"running","uptime_s":8473},{"commit":"efc9857b8379","cpu_pct":2.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.0,"restarts":0,"service":"trader","state":"running","uptime_s":12987}],"cron":{"lab_ops":{"at":"2026-10-26T17:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T17:00:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-26T16:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.2},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T17:03:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T17:03:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
