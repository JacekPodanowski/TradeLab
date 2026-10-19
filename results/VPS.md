# VPS · 2026-10-19 04:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 42m · restarts 3 · CPU 0.0% · mem 72 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 12h 27m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 43m · restarts 3 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 12h 27m · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 3h 16m · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 2h 43m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 43m · restarts 3 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 2h 43m · restarts 3 · CPU 0.0% · mem 429 MiB of 4608 MiB (9%)
- **trader** running (healthy) · up 12h 27m · restarts 0 · CPU 0.5% · mem 226 MiB of 512 MiB (44%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.8 of 95.8 GB used

## Checkout
- main @ 5b23644 (code 268d3a7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-19 04:53 UTC (0m ago) · HEAD last moved 10-19 04:45 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 268d3a7 · dashboard 268d3a7 · lab-api 268d3a7 · lab-sync 268d3a7 · research 268d3a7 · trader a21d698 · main's code 268d3a7

## Cron
- lab_ops: last 10-19 04:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 04:50 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-19 04:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 04:53 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 14910630fc6c · Lab 14910630fc6c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 04:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T04:53:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"268d3a7","commit":"5b23644","head_moved":"2026-10-19T04:45:45+00:00","last_fetch":"2026-10-19T04:53:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"268d3a7","dashboard":"268d3a7","lab-api":"268d3a7","lab-sync":"268d3a7","research":"268d3a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":72.2,"restarts":3,"service":"analyzer","state":"running","uptime_s":9736},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":44859},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":3,"service":"dashboard","state":"running","uptime_s":9800},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.8,"restarts":0,"service":"db","state":"running","uptime_s":44859},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.4,"restarts":10,"service":"harvester","state":"running","uptime_s":11800},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":9796},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.4,"restarts":3,"service":"lab-sync","state":"running","uptime_s":9835},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":428.8,"restarts":3,"service":"research","state":"running","uptime_s":9797},{"commit":"a21d6984b525","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":225.7,"restarts":0,"service":"trader","state":"running","uptime_s":44859}],"cron":{"lab_ops":{"at":"2026-10-19T04:52:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T04:50:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-19T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T04:52:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"14910630fc6c","bundle_pending":null,"lab_bundle":"14910630fc6c","last_ok":"2026-10-19T04:53:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
