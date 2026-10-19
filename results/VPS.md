# VPS · 2026-10-19 02:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 43m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 9h 43m · restarts 0 · CPU 3.4% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 46m · restarts 2 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9h 43m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 32m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 46m · restarts 2 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 47m · restarts 2 · CPU 57.5% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 45m · restarts 2 · CPU 102.1% · mem 2074 MiB of 4608 MiB (45%)
- **trader** running (healthy) · up 9h 43m · restarts 0 · CPU 2.4% · mem 236 MiB of 512 MiB (46%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ ccfb93b (code 268d3a7) · behind main 0 (as of the last fetch) · 0 changed tracked file(s)
- last fetch 10-19 02:09 UTC (-1m ago) · HEAD last moved 10-19 02:09 UTC (-1m ago)
- lock files: none

## Code each service runs
- analyzer 26c08d3 · dashboard 26c08d3 · lab-api 26c08d3 · lab-sync 26c08d3 · research 26c08d3 · trader a21d698 · main's code 268d3a7

## Cron
- lab_ops: last 10-19 02:08 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 02:05 UTC (4m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-19 02:07 UTC (2m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 02:08 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 14910630fc6c · Lab 14910630fc6c · the same

## Research
- ON (default: default on) · queue 54 task(s), about 0.0 h · status 10-19 02:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T02:09:03+00:00","checkout":{"behind":0,"branch":"main","changed":0,"code_commit":"268d3a7","commit":"ccfb93b","head_moved":"2026-10-19T02:09:05+00:00","last_fetch":"2026-10-19T02:09:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"26c08d3","dashboard":"26c08d3","lab-api":"26c08d3","lab-sync":"26c08d3","research":"26c08d3","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.5,"restarts":2,"service":"analyzer","state":"running","uptime_s":2598},{"commit":null,"cpu_pct":3.38,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":35019},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":2,"service":"dashboard","state":"running","uptime_s":2783},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.9,"restarts":0,"service":"db","state":"running","uptime_s":35019},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.2,"restarts":10,"service":"harvester","state":"running","uptime_s":1960},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":2780},{"commit":null,"cpu_pct":57.45,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":2830},{"commit":null,"cpu_pct":102.11,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2073.6,"restarts":2,"service":"research","state":"running","uptime_s":2749},{"commit":"a21d6984b525","cpu_pct":2.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":235.8,"restarts":0,"service":"trader","state":"running","uptime_s":35019}],"cron":{"lab_ops":{"at":"2026-10-19T02:08:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T02:05:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-19T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":54,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T02:09:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"14910630fc6c","bundle_pending":null,"lab_bundle":"14910630fc6c","last_ok":"2026-10-19T02:08:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
