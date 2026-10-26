# VPS · 2026-10-26 20:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 13m · restarts 3 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 16m · restarts 38 · CPU 1.9% · mem 129 MiB of 192 MiB (67%)
- **db** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 19m · restarts 124 · CPU 0.0% · mem 13 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 1h 16m · restarts 3 · CPU 2.6% · mem 33 MiB of 192 MiB (17%)
- **lab-sync** running · up 1h 16m · restarts 3 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 1h 15m · restarts 3 · CPU 113.1% · mem 1663 MiB of 4096 MiB (41%)
- **trader** running (healthy) · up 6h 42m · restarts 0 · CPU 2.1% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ 5632e99 (code 7abfec0) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-26 20:09 UTC (0m ago) · HEAD last moved 10-26 19:56 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 20:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 20:10 UTC (0m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-26 20:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 20:09 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 64 task(s), about 0.0 h · status 10-26 20:08 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T20:10:05+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"7abfec0","commit":"5632e99","head_moved":"2026-10-26T19:56:36+00:00","last_fetch":"2026-10-26T20:09:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.7,"restarts":3,"service":"analyzer","state":"running","uptime_s":4437},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":704682},{"commit":null,"cpu_pct":1.87,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":129.2,"restarts":38,"service":"dashboard","state":"running","uptime_s":4598},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.5,"restarts":0,"service":"db","state":"running","uptime_s":704682},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.9,"restarts":124,"service":"harvester","state":"running","uptime_s":1158},{"commit":null,"cpu_pct":2.62,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":33.4,"restarts":3,"service":"lab-api","state":"running","uptime_s":4604},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.6,"restarts":3,"service":"lab-sync","state":"running","uptime_s":4615},{"commit":null,"cpu_pct":113.1,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1663.0,"restarts":3,"service":"research","state":"running","uptime_s":4553},{"commit":"efc9857b8379","cpu_pct":2.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.2,"restarts":0,"service":"trader","state":"running","uptime_s":24148}],"cron":{"lab_ops":{"at":"2026-10-26T20:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T20:10:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-26T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":64,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T20:08:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T20:09:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
