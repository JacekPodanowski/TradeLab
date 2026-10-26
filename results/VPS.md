# VPS · 2026-10-26 11:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 17m · restarts 13 · CPU 0.0% · mem 81 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 18m · restarts 35 · CPU 0.4% · mem 67 MiB of 192 MiB (35%)
- **db** running (healthy) · up 7d 19h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 11m · restarts 112 · CPU 4.8% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1h 18m · restarts 13 · CPU 11.0% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 18m · restarts 13 · CPU 18.0% · mem 137 MiB of 256 MiB (54%)
- **research** running · up 1h 17m · restarts 13 · CPU 0.0% · mem 234 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 4d 1h · restarts 0 · CPU 5.4% · mem 218 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 2bd6f34 (code b8b04b4) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 11:47 UTC (0m ago) · HEAD last moved 10-26 11:33 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 11:47 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 11:45 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-26 11:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 11:48 UTC (-1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 11:47 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T11:48:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"b8b04b4","commit":"2bd6f34","head_moved":"2026-10-26T11:33:26+00:00","last_fetch":"2026-10-26T11:47:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.8,"restarts":13,"service":"analyzer","state":"running","uptime_s":4632},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":674562},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.0,"restarts":35,"service":"dashboard","state":"running","uptime_s":4706},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.1,"restarts":0,"service":"db","state":"running","uptime_s":674562},{"commit":null,"cpu_pct":4.8,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.0,"restarts":112,"service":"harvester","state":"running","uptime_s":690},{"commit":null,"cpu_pct":10.96,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":4696},{"commit":null,"cpu_pct":17.97,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":137.3,"restarts":13,"service":"lab-sync","state":"running","uptime_s":4729},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":234.5,"restarts":13,"service":"research","state":"running","uptime_s":4675},{"commit":"efc9857b8379","cpu_pct":5.43,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":217.7,"restarts":0,"service":"trader","state":"running","uptime_s":350778}],"cron":{"lab_ops":{"at":"2026-10-26T11:47:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T11:45:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-26T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T11:47:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T11:48:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
