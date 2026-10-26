# VPS · 2026-10-26 23:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 36m · restarts 3 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 8d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 39m · restarts 38 · CPU 0.3% · mem 130 MiB of 192 MiB (68%)
- **db** running (healthy) · up 8d 7h · restarts 0 · CPU 6.6% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 16m · restarts 129 · CPU 0.0% · mem 20 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 4h 39m · restarts 3 · CPU 0.4% · mem 32 MiB of 192 MiB (17%)
- **lab-sync** running · up 4h 39m · restarts 3 · CPU 0.0% · mem 145 MiB of 256 MiB (57%)
- **research** running · up 4h 38m · restarts 3 · CPU 103.2% · mem 1132 MiB of 4096 MiB (28%)
- **trader** running (healthy) · up 10h 5m · restarts 0 · CPU 14.0% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ 4451bdf (code 7abfec0) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 23:32 UTC (0m ago) · HEAD last moved 10-26 23:21 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 23:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 23:30 UTC (2m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-26 23:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 23:32 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 23:32 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T23:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7abfec0","commit":"4451bdf","head_moved":"2026-10-26T23:21:27+00:00","last_fetch":"2026-10-26T23:32:54+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":16614},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":716859},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":129.6,"restarts":38,"service":"dashboard","state":"running","uptime_s":16775},{"commit":null,"cpu_pct":6.64,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.7,"restarts":0,"service":"db","state":"running","uptime_s":716859},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":20.3,"restarts":129,"service":"harvester","state":"running","uptime_s":1007},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":31.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":16781},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":145.4,"restarts":3,"service":"lab-sync","state":"running","uptime_s":16792},{"commit":null,"cpu_pct":103.16,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1132.5,"restarts":3,"service":"research","state":"running","uptime_s":16730},{"commit":"efc9857b8379","cpu_pct":13.99,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.7,"restarts":0,"service":"trader","state":"running","uptime_s":36325}],"cron":{"lab_ops":{"at":"2026-10-26T23:32:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T23:30:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-26T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T23:32:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-26T23:32:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
