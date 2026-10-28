# VPS · 2026-10-28 16:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 49m · restarts 14 · CPU 0.0% · mem 103 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 50m · restarts 49 · CPU 0.2% · mem 107 MiB of 256 MiB (42%)
- **db** running (healthy) · up 9d 23h · restarts 0 · CPU 2.9% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 32m · restarts 4 · CPU 4.0% · mem 374 MiB of 1152 MiB (32%)
- **lab-api** running (healthy) · up 5h 50m · restarts 14 · CPU 0.2% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 5h 51m · restarts 14 · CPU 102.4% · mem 199 MiB of 256 MiB (78%)
- **research** running · up 5h 50m · restarts 14 · CPU 104.1% · mem 1222 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 2d 2h · restarts 0 · CPU 14.6% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.0 of 95.8 GB used

## Checkout
- main @ 9cad378 (code 28893fa) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-28 16:10 UTC (1m ago) · HEAD last moved 10-28 16:05 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 16:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 16:10 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-28 16:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 16:11 UTC (-1m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 16:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T16:11:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"28893fa","commit":"9cad378","head_moved":"2026-10-28T16:05:51+00:00","last_fetch":"2026-10-28T16:10:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":102.8,"restarts":14,"service":"analyzer","state":"running","uptime_s":20992},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":863140},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":107.4,"restarts":49,"service":"dashboard","state":"running","uptime_s":21041},{"commit":null,"cpu_pct":2.91,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.9,"restarts":0,"service":"db","state":"running","uptime_s":863140},{"commit":null,"cpu_pct":4.03,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":374.3,"restarts":4,"service":"harvester","state":"running","uptime_s":1935},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.4,"restarts":14,"service":"lab-api","state":"running","uptime_s":21025},{"commit":null,"cpu_pct":102.37,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":198.6,"restarts":14,"service":"lab-sync","state":"running","uptime_s":21073},{"commit":null,"cpu_pct":104.09,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1221.6,"restarts":14,"service":"research","state":"running","uptime_s":21040},{"commit":"efc9857b8379","cpu_pct":14.59,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.8,"restarts":0,"service":"trader","state":"running","uptime_s":182606}],"cron":{"lab_ops":{"at":"2026-10-28T16:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T16:10:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-28T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T16:10:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T16:11:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
