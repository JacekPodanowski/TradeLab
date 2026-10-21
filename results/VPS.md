# VPS · 2026-10-21 04:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 30m · restarts 3 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 33m · restarts 16 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 12h · restarts 0 · CPU 7.5% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 6h 33m · restarts 0 · CPU 87.7% · mem 480 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 2h 33m · restarts 3 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 34m · restarts 4 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 2h 32m · restarts 4 · CPU 0.0% · mem 659 MiB of 5632 MiB (12%)
- **trader** running (healthy) · up 15h 10m · restarts 0 · CPU 0.6% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ b6d2bab (code d1b79a5) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-21 04:55 UTC (0m ago) · HEAD last moved 10-21 04:43 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 04:55 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 04:55 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-21 04:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 04:55 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 3fd14c777ed2 · Lab 3fd14c777ed2 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 04:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T04:56:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"d1b79a5","commit":"b6d2bab","head_moved":"2026-10-21T04:43:35+00:00","last_fetch":"2026-10-21T04:55:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":9013},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":217839},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":16,"service":"dashboard","state":"running","uptime_s":9208},{"commit":null,"cpu_pct":7.5,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":217839},{"commit":null,"cpu_pct":87.72,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":479.8,"restarts":0,"service":"harvester","state":"running","uptime_s":23630},{"commit":null,"cpu_pct":0.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":9224},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.4,"restarts":4,"service":"lab-sync","state":"running","uptime_s":9264},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":658.7,"restarts":4,"service":"research","state":"running","uptime_s":9162},{"commit":"a21d6984b525","cpu_pct":0.6,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":54624}],"cron":{"lab_ops":{"at":"2026-10-21T04:55:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T04:55:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-21T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T04:55:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3fd14c777ed2","bundle_pending":null,"lab_bundle":"3fd14c777ed2","last_ok":"2026-10-21T04:55:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
