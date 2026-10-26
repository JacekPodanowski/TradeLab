# VPS · 2026-10-26 13:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 34m · restarts 13 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 35m · restarts 35 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 6m · restarts 114 · CPU 78.2% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2h 35m · restarts 13 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 35m · restarts 13 · CPU 0.0% · mem 119 MiB of 256 MiB (46%)
- **research** running · up 2h 34m · restarts 13 · CPU 170.2% · mem 816 MiB of 6144 MiB (13%)
- **trader** running (healthy) · up 4d 2h · restarts 0 · CPU 18.8% · mem 220 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.2 of 95.8 GB used

## Checkout
- main @ a5f3e1b (code b8b04b4) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-26 13:04 UTC (0m ago) · HEAD last moved 10-26 12:52 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 13:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 13:05 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-26 12:07 UTC (58m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 13:04 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 13:03 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T13:05:05+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"b8b04b4","commit":"a5f3e1b","head_moved":"2026-10-26T12:52:07+00:00","last_fetch":"2026-10-26T13:04:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":9252},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":679182},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":35,"service":"dashboard","state":"running","uptime_s":9326},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.0,"restarts":0,"service":"db","state":"running","uptime_s":679182},{"commit":null,"cpu_pct":78.23,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.3,"restarts":114,"service":"harvester","state":"running","uptime_s":378},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":9316},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.9,"restarts":13,"service":"lab-sync","state":"running","uptime_s":9349},{"commit":null,"cpu_pct":170.15,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":815.6,"restarts":13,"service":"research","state":"running","uptime_s":9295},{"commit":"efc9857b8379","cpu_pct":18.81,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.8,"restarts":0,"service":"trader","state":"running","uptime_s":355398}],"cron":{"lab_ops":{"at":"2026-10-26T13:04:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T13:05:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-26T12:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.2},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T13:03:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T13:04:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
