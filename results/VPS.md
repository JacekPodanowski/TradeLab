# VPS · 2026-10-26 19:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 40m · restarts 3 · CPU 0.0% · mem 46 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 43m · restarts 38 · CPU 0.8% · mem 129 MiB of 192 MiB (67%)
- **db** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 27m · restarts 123 · CPU 8.7% · mem 433 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 43m · restarts 3 · CPU 0.3% · mem 66 MiB of 192 MiB (34%)
- **lab-sync** running · up 43m · restarts 3 · CPU 1.9% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 42m · restarts 3 · CPU 141.4% · mem 1694 MiB of 4096 MiB (41%)
- **trader** running (healthy) · up 6h 9m · restarts 0 · CPU 5.7% · mem 187 MiB of 512 MiB (37%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ 6077643 (code 7abfec0) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-26 19:36 UTC (0m ago) · HEAD last moved 10-26 19:24 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 19:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 19:35 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-26 19:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 19:36 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 204 task(s), about 0.1 h · status 10-26 19:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T19:37:04+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"7abfec0","commit":"6077643","head_moved":"2026-10-26T19:24:55+00:00","last_fetch":"2026-10-26T19:36:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":45.7,"restarts":3,"service":"analyzer","state":"running","uptime_s":2456},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":702701},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":129.2,"restarts":38,"service":"dashboard","state":"running","uptime_s":2616},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.1,"restarts":0,"service":"db","state":"running","uptime_s":702701},{"commit":null,"cpu_pct":8.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":432.8,"restarts":123,"service":"harvester","state":"running","uptime_s":1643},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":2622},{"commit":null,"cpu_pct":1.94,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.7,"restarts":3,"service":"lab-sync","state":"running","uptime_s":2634},{"commit":null,"cpu_pct":141.41,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1693.7,"restarts":3,"service":"research","state":"running","uptime_s":2572},{"commit":"efc9857b8379","cpu_pct":5.66,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":187.1,"restarts":0,"service":"trader","state":"running","uptime_s":22166}],"cron":{"lab_ops":{"at":"2026-10-26T19:36:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T19:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-26T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":204,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T19:36:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T19:36:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
