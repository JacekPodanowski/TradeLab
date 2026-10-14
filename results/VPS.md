# VPS · 2026-10-14 12:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 18m · restarts 32 · CPU 0.0% · mem 476 MiB of 768 MiB (62%)
- **autoheal** running (healthy) · up 3d 17h · restarts 0 · CPU 5.2% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 17h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 16m · restarts 6 · CPU 3.1% · mem 385 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 11h 22m · restarts 26 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 11h 22m · restarts 32 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 11h 12m · restarts 33 · CPU 112.1% · mem 1216 MiB of 5632 MiB (22%)
- **trader** running (healthy) · up 9h 32m · restarts 0 · CPU 1.5% · mem 71 MiB of 256 MiB (28%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ 5195876 (code 197f6ef) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-14 12:40 UTC (0m ago) · HEAD last moved 10-14 12:30 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 12:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 12:40 UTC (1m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-14 12:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 12:40 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 246 task(s), about 0.1 h · status 10-14 12:41 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (12×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T12:41:04+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"197f6ef","commit":"5195876","head_moved":"2026-10-14T12:30:24+00:00","last_fetch":"2026-10-14T12:40:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":476.0,"restarts":32,"service":"analyzer","state":"running","uptime_s":40710},{"commit":null,"cpu_pct":5.24,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":321794},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.7,"restarts":0,"service":"db","state":"running","uptime_s":235780},{"commit":null,"cpu_pct":3.07,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.2,"restarts":6,"service":"harvester","state":"running","uptime_s":1009},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.5,"restarts":26,"service":"lab-api","state":"running","uptime_s":40943},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.8,"restarts":32,"service":"lab-sync","state":"running","uptime_s":40979},{"commit":null,"cpu_pct":112.08,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1215.5,"restarts":33,"service":"research","state":"running","uptime_s":40360},{"commit":"a21d6984b525","cpu_pct":1.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.6,"restarts":0,"service":"trader","state":"running","uptime_s":34362}],"cron":{"lab_ops":{"at":"2026-10-14T12:40:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T12:40:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-14T12:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{"tradelab-research":{"count":12,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":246,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T12:41:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T12:40:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
