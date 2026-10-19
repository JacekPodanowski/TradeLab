# VPS · 2026-10-19 09:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 46m · restarts 4 · CPU 0.0% · mem 71 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 16h 41m · restarts 0 · CPU 2.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 49m · restarts 4 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 16h 41m · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 7h 30m · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 49m · restarts 4 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 49m · restarts 4 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 1h 48m · restarts 4 · CPU 0.1% · mem 767 MiB of 4608 MiB (17%)
- **trader** running (healthy) · up 16h 41m · restarts 0 · CPU 0.3% · mem 227 MiB of 512 MiB (44%)

## Disk
- data/: 6.14 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.9 of 95.8 GB used

## Checkout
- main @ 6413254 (code d003c00) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-19 09:06 UTC (0m ago) · HEAD last moved 10-19 08:51 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer d003c00 · dashboard d003c00 · lab-api d003c00 · lab-sync d003c00 · research d003c00 · trader a21d698 · main's code d003c00

## Cron
- lab_ops: last 10-19 09:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 09:05 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-19 09:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 09:06 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 9bcb27ee2071 · Lab 9bcb27ee2071 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 09:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T09:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d003c00","commit":"6413254","head_moved":"2026-10-19T08:51:36+00:00","last_fetch":"2026-10-19T09:06:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d003c00","dashboard":"d003c00","lab-api":"d003c00","lab-sync":"d003c00","research":"d003c00","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":70.9,"restarts":4,"service":"analyzer","state":"running","uptime_s":6376},{"commit":null,"cpu_pct":2.15,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":60099},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":4,"service":"dashboard","state":"running","uptime_s":6552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.7,"restarts":0,"service":"db","state":"running","uptime_s":60099},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.6,"restarts":10,"service":"harvester","state":"running","uptime_s":27040},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":6547},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.8,"restarts":4,"service":"lab-sync","state":"running","uptime_s":6585},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":766.6,"restarts":4,"service":"research","state":"running","uptime_s":6519},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":227.0,"restarts":0,"service":"trader","state":"running","uptime_s":60099}],"cron":{"lab_ops":{"at":"2026-10-19T09:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T09:05:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-19T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.14,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.9},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T09:06:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9bcb27ee2071","bundle_pending":null,"lab_bundle":"9bcb27ee2071","last_ok":"2026-10-19T09:06:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
