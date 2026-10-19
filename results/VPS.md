# VPS · 2026-10-19 09:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 30m · restarts 4 · CPU 0.0% · mem 71 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 17h 25m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 33m · restarts 4 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 17h 25m · restarts 0 · CPU 0.8% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 8h 14m · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 2h 33m · restarts 4 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 33m · restarts 4 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 2h 32m · restarts 4 · CPU 0.3% · mem 747 MiB of 4608 MiB (16%)
- **trader** running (healthy) · up 17h 25m · restarts 0 · CPU 0.2% · mem 227 MiB of 512 MiB (44%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.9 of 95.8 GB used

## Checkout
- main @ c9af366 (code d003c00) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-19 09:50 UTC (0m ago) · HEAD last moved 10-19 09:38 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer d003c00 · dashboard d003c00 · lab-api d003c00 · lab-sync d003c00 · research d003c00 · trader a21d698 · main's code d003c00

## Cron
- lab_ops: last 10-19 09:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 09:50 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-19 09:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 09:50 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 9bcb27ee2071 · Lab 9bcb27ee2071 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 09:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T09:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d003c00","commit":"c9af366","head_moved":"2026-10-19T09:38:39+00:00","last_fetch":"2026-10-19T09:50:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d003c00","dashboard":"d003c00","lab-api":"d003c00","lab-sync":"d003c00","research":"d003c00","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":70.9,"restarts":4,"service":"analyzer","state":"running","uptime_s":9017},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":62739},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":4,"service":"dashboard","state":"running","uptime_s":9192},{"commit":null,"cpu_pct":0.79,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.9,"restarts":0,"service":"db","state":"running","uptime_s":62739},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.4,"restarts":10,"service":"harvester","state":"running","uptime_s":29680},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":9187},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.2,"restarts":4,"service":"lab-sync","state":"running","uptime_s":9225},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":746.7,"restarts":4,"service":"research","state":"running","uptime_s":9159},{"commit":"a21d6984b525","cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":226.8,"restarts":0,"service":"trader","state":"running","uptime_s":62739}],"cron":{"lab_ops":{"at":"2026-10-19T09:50:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T09:50:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-19T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.9},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T09:50:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9bcb27ee2071","bundle_pending":null,"lab_bundle":"9bcb27ee2071","last_ok":"2026-10-19T09:50:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
