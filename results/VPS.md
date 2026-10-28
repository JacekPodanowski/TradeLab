# VPS · 2026-10-28 16:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 22m · restarts 14 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 23m · restarts 49 · CPU 0.2% · mem 107 MiB of 256 MiB (42%)
- **db** running (healthy) · up 10d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 5m · restarts 4 · CPU 18.0% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 6h 23m · restarts 14 · CPU 0.2% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 6h 24m · restarts 14 · CPU 0.0% · mem 124 MiB of 256 MiB (48%)
- **research** running · up 6h 23m · restarts 14 · CPU 0.1% · mem 1013 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 3h · restarts 0 · CPU 10.1% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.0 of 95.8 GB used

## Checkout
- main @ d2256a1 (code 28893fa) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 16:43 UTC (0m ago) · HEAD last moved 10-28 16:37 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 16:43 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-28 16:40 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-28 16:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 16:43 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 16:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T16:44:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"28893fa","commit":"d2256a1","head_moved":"2026-10-28T16:37:26+00:00","last_fetch":"2026-10-28T16:43:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.8,"restarts":14,"service":"analyzer","state":"running","uptime_s":22972},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":865119},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":107.3,"restarts":49,"service":"dashboard","state":"running","uptime_s":23021},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":865119},{"commit":null,"cpu_pct":17.96,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":387.7,"restarts":4,"service":"harvester","state":"running","uptime_s":3914},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.3,"restarts":14,"service":"lab-api","state":"running","uptime_s":23004},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.6,"restarts":14,"service":"lab-sync","state":"running","uptime_s":23052},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1013.0,"restarts":14,"service":"research","state":"running","uptime_s":23020},{"commit":"efc9857b8379","cpu_pct":10.05,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.8,"restarts":0,"service":"trader","state":"running","uptime_s":184585}],"cron":{"lab_ops":{"at":"2026-10-28T16:43:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-28T16:40:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-28T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T16:43:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T16:43:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
