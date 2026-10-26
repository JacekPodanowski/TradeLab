# VPS · 2026-10-26 19:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 3 · CPU 0.0% · mem 46 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 2h · restarts 0 · CPU 11.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 21m · restarts 38 · CPU 0.2% · mem 131 MiB of 192 MiB (68%)
- **db** running (healthy) · up 8d 2h · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 5m · restarts 123 · CPU 22.3% · mem 392 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 21m · restarts 3 · CPU 0.2% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 21m · restarts 3 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 20m · restarts 3 · CPU 234.9% · mem 1661 MiB of 4096 MiB (41%)
- **trader** running (healthy) · up 5h 47m · restarts 0 · CPU 2.9% · mem 187 MiB of 512 MiB (37%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 30.9 of 95.8 GB used

## Checkout
- main @ 4810e4d (code 7abfec0) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-26 19:14 UTC (0m ago) · HEAD last moved 10-26 19:09 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 19:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 19:15 UTC (-1m ago), exit 0, 4.3 s
- trader_autodeploy: last 10-26 19:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 19:14 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 287 task(s), about 0.1 h · status 10-26 19:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T19:15:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7abfec0","commit":"4810e4d","head_moved":"2026-10-26T19:09:09+00:00","last_fetch":"2026-10-26T19:14:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":45.7,"restarts":3,"service":"analyzer","state":"running","uptime_s":1137},{"commit":null,"cpu_pct":11.02,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":701382},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":131.4,"restarts":38,"service":"dashboard","state":"running","uptime_s":1298},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.4,"restarts":0,"service":"db","state":"running","uptime_s":701382},{"commit":null,"cpu_pct":22.34,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":392.5,"restarts":123,"service":"harvester","state":"running","uptime_s":324},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.4,"restarts":3,"service":"lab-api","state":"running","uptime_s":1304},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":1316},{"commit":null,"cpu_pct":234.93,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1660.9,"restarts":3,"service":"research","state":"running","uptime_s":1253},{"commit":"efc9857b8379","cpu_pct":2.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":187.4,"restarts":0,"service":"trader","state":"running","uptime_s":20848}],"cron":{"lab_ops":{"at":"2026-10-26T19:14:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T19:15:06+00:00","exit":0,"seconds":4.3},"trader_autodeploy":{"at":"2026-10-26T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":30.9},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":287,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T19:14:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T19:14:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
