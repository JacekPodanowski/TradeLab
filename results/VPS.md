# VPS · 2026-10-26 18:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 2h · restarts 0 · CPU 6.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10m · restarts 37 · CPU 30.8% · mem 179 MiB of 192 MiB (93%)
- **db** running (healthy) · up 8d 2h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 3m · restarts 122 · CPU 4.0% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 10m · restarts 2 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 2 · CPU 0.1% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 10m · restarts 2 · CPU 0.0% · mem 191 MiB of 4096 MiB (5%)
- **trader** running (healthy) · up 5h 4m · restarts 0 · CPU 4.4% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 28.1 of 95.8 GB used

## Checkout
- main @ 7b6d21a (code b1c960a) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-26 18:32 UTC (0m ago) · HEAD last moved 10-26 18:32 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer b1c960a · dashboard b1c960a · lab-api b1c960a · lab-sync b1c960a · research b1c960a · trader efc9857 · main's code b1c960a

## Cron
- lab_ops: last 10-26 18:31 UTC (1m ago), exit 0, 0.7 s
- lab_watchdog: last 10-26 18:30 UTC (1m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-26 18:07 UTC (24m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 18:31 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 931b2d7203a5 · Lab 931b2d7203a5 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 18:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T18:32:02+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"b1c960a","commit":"7b6d21a","head_moved":"2026-10-26T18:32:00+00:00","last_fetch":"2026-10-26T18:32:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b1c960a","dashboard":"b1c960a","lab-api":"b1c960a","lab-sync":"b1c960a","research":"b1c960a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":363},{"commit":null,"cpu_pct":6.81,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":698799},{"commit":null,"cpu_pct":30.77,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":179.3,"restarts":37,"service":"dashboard","state":"running","uptime_s":639},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.6,"restarts":0,"service":"db","state":"running","uptime_s":698799},{"commit":null,"cpu_pct":4.01,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.0,"restarts":122,"service":"harvester","state":"running","uptime_s":207},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":647},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":651},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":190.8,"restarts":2,"service":"research","state":"running","uptime_s":631},{"commit":"efc9857b8379","cpu_pct":4.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.9,"restarts":0,"service":"trader","state":"running","uptime_s":18265}],"cron":{"lab_ops":{"at":"2026-10-26T18:31:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-26T18:30:05+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-26T18:07:08+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":28.1},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T18:31:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"931b2d7203a5","bundle_pending":null,"lab_bundle":"931b2d7203a5","last_ok":"2026-10-26T18:31:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
