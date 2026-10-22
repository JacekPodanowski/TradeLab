# VPS · 2026-10-22 13:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 56m · restarts 3 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 20h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 56m · restarts 25 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 20h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 8m · restarts 11 · CPU 1.5% · mem 388 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 56m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 56m · restarts 3 · CPU 39.1% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 56m · restarts 3 · CPU 0.0% · mem 242 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 2h 50m · restarts 0 · CPU 3.3% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ a16ef93 (code 85912dc) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 13:11 UTC (0m ago) · HEAD last moved 10-22 13:02 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 85912dc · dashboard 85912dc · lab-api 85912dc · lab-sync 85912dc · research 85912dc · trader efc9857 · main's code 85912dc

## Cron
- lab_ops: last 10-22 13:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 13:10 UTC (2m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-22 13:07 UTC (4m ago), exit 0, 2.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 13:12 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 13:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T13:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"85912dc","commit":"a16ef93","head_moved":"2026-10-22T13:02:45+00:00","last_fetch":"2026-10-22T13:11:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"85912dc","dashboard":"85912dc","lab-api":"85912dc","lab-sync":"85912dc","research":"85912dc","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":3,"service":"analyzer","state":"running","uptime_s":3373},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":333999},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":25,"service":"dashboard","state":"running","uptime_s":3401},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":333999},{"commit":null,"cpu_pct":1.49,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":387.7,"restarts":11,"service":"harvester","state":"running","uptime_s":7723},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":3401},{"commit":null,"cpu_pct":39.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.6,"restarts":3,"service":"lab-sync","state":"running","uptime_s":3408},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":242.0,"restarts":3,"service":"research","state":"running","uptime_s":3392},{"commit":"efc9857b8379","cpu_pct":3.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":10215}],"cron":{"lab_ops":{"at":"2026-10-22T13:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T13:10:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-22T13:07:04+00:00","exit":0,"seconds":2.6}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T13:11:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T13:12:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
