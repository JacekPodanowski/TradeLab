# VPS · 2026-10-19 11:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 3m · restarts 5 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 19h 13m · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 8m · restarts 5 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 19h 13m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 10h 2m · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 7m · restarts 5 · CPU 16.2% · mem 75 MiB of 256 MiB (29%)
- **lab-sync** running · up 1h 8m · restarts 5 · CPU 102.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 8m · restarts 5 · CPU 0.0% · mem 236 MiB of 4608 MiB (5%)
- **trader** running (healthy) · up 19h 13m · restarts 0 · CPU 0.4% · mem 225 MiB of 512 MiB (44%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.9 of 95.8 GB used

## Checkout
- main @ 917fa43 (code 5958b29) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-19 11:38 UTC (1m ago) · HEAD last moved 10-19 11:33 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5958b29 · dashboard 5958b29 · lab-api 5958b29 · lab-sync 5958b29 · research 5958b29 · trader a21d698 · main's code 5958b29

## Cron
- lab_ops: last 10-19 11:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 11:35 UTC (4m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-19 11:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 11:39 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 9bcb27ee2071 · Lab 9bcb27ee2071 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 11:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T11:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5958b29","commit":"917fa43","head_moved":"2026-10-19T11:33:52+00:00","last_fetch":"2026-10-19T11:38:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5958b29","dashboard":"5958b29","lab-api":"5958b29","lab-sync":"5958b29","research":"5958b29","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.8,"restarts":5,"service":"analyzer","state":"running","uptime_s":3797},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":69219},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.3,"restarts":5,"service":"dashboard","state":"running","uptime_s":4086},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.2,"restarts":0,"service":"db","state":"running","uptime_s":69219},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.6,"restarts":10,"service":"harvester","state":"running","uptime_s":36160},{"commit":null,"cpu_pct":16.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.0,"restarts":5,"service":"lab-api","state":"running","uptime_s":4078},{"commit":null,"cpu_pct":102.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.7,"restarts":5,"service":"lab-sync","state":"running","uptime_s":4089},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":235.8,"restarts":5,"service":"research","state":"running","uptime_s":4086},{"commit":"a21d6984b525","cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":224.8,"restarts":0,"service":"trader","state":"running","uptime_s":69219}],"cron":{"lab_ops":{"at":"2026-10-19T11:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T11:35:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-19T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.9},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T11:38:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9bcb27ee2071","bundle_pending":null,"lab_bundle":"9bcb27ee2071","last_ok":"2026-10-19T11:39:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
