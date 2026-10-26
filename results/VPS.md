# VPS · 2026-10-26 12:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 1m · restarts 13 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 20h · restarts 0 · CPU 9.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 2m · restarts 35 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 14m · restarts 113 · CPU 6.1% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 2m · restarts 13 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 2m · restarts 13 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 2h 1m · restarts 13 · CPU 0.0% · mem 250 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 4d 2h · restarts 0 · CPU 13.4% · mem 220 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 0117fab (code b8b04b4) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-26 12:31 UTC (0m ago) · HEAD last moved 10-26 12:21 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 12:31 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-26 12:30 UTC (1m ago), exit 0, 6.0 s
- trader_autodeploy: last 10-26 12:07 UTC (25m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 12:31 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 12:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T12:32:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"b8b04b4","commit":"0117fab","head_moved":"2026-10-26T12:21:17+00:00","last_fetch":"2026-10-26T12:31:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":7271},{"commit":null,"cpu_pct":9.65,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":677201},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":35,"service":"dashboard","state":"running","uptime_s":7345},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.0,"restarts":0,"service":"db","state":"running","uptime_s":677201},{"commit":null,"cpu_pct":6.07,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.0,"restarts":113,"service":"harvester","state":"running","uptime_s":864},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":7336},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.2,"restarts":13,"service":"lab-sync","state":"running","uptime_s":7369},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":250.5,"restarts":13,"service":"research","state":"running","uptime_s":7314},{"commit":"efc9857b8379","cpu_pct":13.39,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.7,"restarts":0,"service":"trader","state":"running","uptime_s":353417}],"cron":{"lab_ops":{"at":"2026-10-26T12:31:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-26T12:30:08+00:00","exit":0,"seconds":6.0},"trader_autodeploy":{"at":"2026-10-26T12:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T12:31:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T12:31:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
