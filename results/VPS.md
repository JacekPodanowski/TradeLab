# VPS · 2026-10-14 13:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 51m · restarts 32 · CPU 0.0% · mem 466 MiB of 768 MiB (61%)
- **autoheal** running (healthy) · up 3d 17h · restarts 0 · CPU 3.1% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 18h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 49m · restarts 6 · CPU 9.9% · mem 384 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 11h 55m · restarts 26 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 11h 55m · restarts 32 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 11h 45m · restarts 33 · CPU 0.0% · mem 443 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 10h 5m · restarts 0 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ b005d41 (code 197f6ef) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-14 13:13 UTC (0m ago) · HEAD last moved 10-14 13:01 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 13:13 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 13:10 UTC (4m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-14 13:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 13:13 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 13:13 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (5×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T13:14:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"197f6ef","commit":"b005d41","head_moved":"2026-10-14T13:01:41+00:00","last_fetch":"2026-10-14T13:13:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":466.2,"restarts":32,"service":"analyzer","state":"running","uptime_s":42688},{"commit":null,"cpu_pct":3.12,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":323772},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.7,"restarts":0,"service":"db","state":"running","uptime_s":237759},{"commit":null,"cpu_pct":9.94,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":384.0,"restarts":6,"service":"harvester","state":"running","uptime_s":2987},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.5,"restarts":26,"service":"lab-api","state":"running","uptime_s":42922},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.5,"restarts":32,"service":"lab-sync","state":"running","uptime_s":42957},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":442.6,"restarts":33,"service":"research","state":"running","uptime_s":42338},{"commit":"a21d6984b525","cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.7,"restarts":0,"service":"trader","state":"running","uptime_s":36341}],"cron":{"lab_ops":{"at":"2026-10-14T13:13:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T13:10:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-14T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{"tradelab-research":{"count":5,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T13:13:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T13:13:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
