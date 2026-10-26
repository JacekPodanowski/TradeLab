# VPS · 2026-10-26 12:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 12m · restarts 13 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 13m · restarts 35 · CPU 0.4% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 25m · restarts 113 · CPU 0.0% · mem 19 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 2h 13m · restarts 13 · CPU 3.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 13m · restarts 13 · CPU 0.0% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 2h 12m · restarts 13 · CPU 0.0% · mem 254 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 4d 2h · restarts 0 · CPU 3.5% · mem 220 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 8ade49e (code b8b04b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 12:42 UTC (0m ago) · HEAD last moved 10-26 12:36 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer b8b04b4 · dashboard b8b04b4 · lab-api b8b04b4 · lab-sync b8b04b4 · research b8b04b4 · trader efc9857 · main's code b8b04b4

## Cron
- lab_ops: last 10-26 12:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 12:40 UTC (3m ago), exit 0, 3.7 s
- trader_autodeploy: last 10-26 12:07 UTC (36m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 12:42 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 12:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T12:43:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b8b04b4","commit":"8ade49e","head_moved":"2026-10-26T12:36:17+00:00","last_fetch":"2026-10-26T12:42:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b8b04b4","dashboard":"b8b04b4","lab-api":"b8b04b4","lab-sync":"b8b04b4","research":"b8b04b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":7931},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":677861},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":35,"service":"dashboard","state":"running","uptime_s":8006},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.1,"restarts":0,"service":"db","state":"running","uptime_s":677861},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":18.8,"restarts":113,"service":"harvester","state":"running","uptime_s":1524},{"commit":null,"cpu_pct":3.18,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":13,"service":"lab-api","state":"running","uptime_s":7996},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.4,"restarts":13,"service":"lab-sync","state":"running","uptime_s":8029},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":254.1,"restarts":13,"service":"research","state":"running","uptime_s":7974},{"commit":"efc9857b8379","cpu_pct":3.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.7,"restarts":0,"service":"trader","state":"running","uptime_s":354077}],"cron":{"lab_ops":{"at":"2026-10-26T12:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T12:40:05+00:00","exit":0,"seconds":3.7},"trader_autodeploy":{"at":"2026-10-26T12:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T12:42:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T12:42:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
