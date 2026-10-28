# VPS · 2026-10-28 17:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 44m · restarts 14 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 0h · restarts 0 · CPU 2.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 45m · restarts 49 · CPU 0.2% · mem 107 MiB of 256 MiB (42%)
- **db** running (healthy) · up 10d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 27m · restarts 4 · CPU 12.7% · mem 460 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 6h 45m · restarts 14 · CPU 0.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 6h 46m · restarts 14 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 6h 45m · restarts 14 · CPU 0.0% · mem 1010 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 3h · restarts 0 · CPU 3.5% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.0 of 95.8 GB used

## Checkout
- main @ 80acd53 (code 28893fa) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-28 17:05 UTC (0m ago) · HEAD last moved 10-28 16:53 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 17:05 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-28 17:05 UTC (0m ago), exit 0, 4.1 s
- trader_autodeploy: last 10-28 16:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 17:05 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 17:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T17:06:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"28893fa","commit":"80acd53","head_moved":"2026-10-28T16:53:21+00:00","last_fetch":"2026-10-28T17:05:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.8,"restarts":14,"service":"analyzer","state":"running","uptime_s":24292},{"commit":null,"cpu_pct":2.87,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":866440},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":107.3,"restarts":49,"service":"dashboard","state":"running","uptime_s":24341},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":866440},{"commit":null,"cpu_pct":12.72,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":460.4,"restarts":4,"service":"harvester","state":"running","uptime_s":5235},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.3,"restarts":14,"service":"lab-api","state":"running","uptime_s":24325},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.9,"restarts":14,"service":"lab-sync","state":"running","uptime_s":24373},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1010.0,"restarts":14,"service":"research","state":"running","uptime_s":24340},{"commit":"efc9857b8379","cpu_pct":3.55,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.9,"restarts":0,"service":"trader","state":"running","uptime_s":185906}],"cron":{"lab_ops":{"at":"2026-10-28T17:05:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-28T17:05:07+00:00","exit":0,"seconds":4.1},"trader_autodeploy":{"at":"2026-10-28T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T17:05:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T17:05:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
