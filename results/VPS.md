# VPS · 2026-10-28 15:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 5m · restarts 14 · CPU 0.0% · mem 36 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 9d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 6m · restarts 49 · CPU 0.4% · mem 107 MiB of 256 MiB (42%)
- **db** running (healthy) · up 9d 23h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 4h 46m · restarts 3 · CPU 6.9% · mem 504 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 5h 6m · restarts 14 · CPU 0.2% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 5h 7m · restarts 14 · CPU 0.0% · mem 176 MiB of 256 MiB (69%)
- **research** running · up 5h 6m · restarts 14 · CPU 0.8% · mem 1007 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 1h · restarts 0 · CPU 15.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.0 of 95.8 GB used

## Checkout
- main @ 4933adb (code 28893fa) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-28 15:26 UTC (0m ago) · HEAD last moved 10-28 15:19 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 15:26 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-28 15:25 UTC (2m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-28 15:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 15:26 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 15:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T15:27:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"28893fa","commit":"4933adb","head_moved":"2026-10-28T15:19:50+00:00","last_fetch":"2026-10-28T15:26:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":36.4,"restarts":14,"service":"analyzer","state":"running","uptime_s":18354},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":860501},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":107.4,"restarts":49,"service":"dashboard","state":"running","uptime_s":18402},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.3,"restarts":0,"service":"db","state":"running","uptime_s":860501},{"commit":null,"cpu_pct":6.94,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":503.9,"restarts":3,"service":"harvester","state":"running","uptime_s":17194},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.3,"restarts":14,"service":"lab-api","state":"running","uptime_s":18386},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":175.8,"restarts":14,"service":"lab-sync","state":"running","uptime_s":18434},{"commit":null,"cpu_pct":0.81,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1007.0,"restarts":14,"service":"research","state":"running","uptime_s":18401},{"commit":"efc9857b8379","cpu_pct":15.73,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":179967}],"cron":{"lab_ops":{"at":"2026-10-28T15:26:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-28T15:25:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-28T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T15:26:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T15:26:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
