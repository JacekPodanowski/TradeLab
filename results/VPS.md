# VPS · 2026-10-19 01:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 32m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 9h 32m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 35m · restarts 2 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9h 32m · restarts 0 · CPU 3.9% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 21m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 35m · restarts 2 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 36m · restarts 2 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 34m · restarts 2 · CPU 0.2% · mem 1826 MiB of 4608 MiB (40%)
- **trader** running (healthy) · up 9h 32m · restarts 0 · CPU 1.4% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 39e7d94 (code 26c08d3) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 01:57 UTC (0m ago) · HEAD last moved 10-19 01:53 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 26c08d3 · dashboard 26c08d3 · lab-api 26c08d3 · lab-sync 26c08d3 · research 26c08d3 · trader a21d698 · main's code 26c08d3

## Cron
- lab_ops: last 10-19 01:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 01:55 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-19 01:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 01:57 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 14910630fc6c · Lab 14910630fc6c · the same

## Research
- ON (default: default on) · queue 117 task(s), about 0.0 h · status 10-19 01:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T01:58:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"26c08d3","commit":"39e7d94","head_moved":"2026-10-19T01:53:23+00:00","last_fetch":"2026-10-19T01:57:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"26c08d3","dashboard":"26c08d3","lab-api":"26c08d3","lab-sync":"26c08d3","research":"26c08d3","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.5,"restarts":2,"service":"analyzer","state":"running","uptime_s":1938},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":34359},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":2,"service":"dashboard","state":"running","uptime_s":2123},{"commit":null,"cpu_pct":3.88,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.9,"restarts":0,"service":"db","state":"running","uptime_s":34359},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.2,"restarts":10,"service":"harvester","state":"running","uptime_s":1300},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":2120},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":2170},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1825.8,"restarts":2,"service":"research","state":"running","uptime_s":2089},{"commit":"a21d6984b525","cpu_pct":1.39,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.1,"restarts":0,"service":"trader","state":"running","uptime_s":34359}],"cron":{"lab_ops":{"at":"2026-10-19T01:57:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T01:55:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-19T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":117,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T01:57:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"14910630fc6c","bundle_pending":null,"lab_bundle":"14910630fc6c","last_ok":"2026-10-19T01:57:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
