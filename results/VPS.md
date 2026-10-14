# VPS · 2026-10-14 04:31 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 8m · restarts 32 · CPU 0.0% · mem 387 MiB of 768 MiB (50%)
- **autoheal** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 2d 9h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 2h 19m · restarts 1 · CPU 3.0% · mem 558 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 3h 12m · restarts 26 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 3h 12m · restarts 32 · CPU 0.0% · mem 101 MiB of 256 MiB (40%)
- **research** running · up 3h 2m · restarts 33 · CPU 0.1% · mem 674 MiB of 5632 MiB (12%)
- **trader** running (healthy) · up 1h 22m · restarts 0 · CPU 2.1% · mem 67 MiB of 256 MiB (26%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.1 of 95.8 GB used

## Checkout
- main @ e2bb361 (code 197f6ef) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-14 04:30 UTC (0m ago) · HEAD last moved 10-14 04:26 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 04:30 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 04:30 UTC (0m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-14 04:07 UTC (24m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 04:30 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader bb1f6916b596 · Lab bb1f6916b596 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 04:30 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T04:31:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"197f6ef","commit":"e2bb361","head_moved":"2026-10-14T04:26:08+00:00","last_fetch":"2026-10-14T04:30:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":386.9,"restarts":32,"service":"analyzer","state":"running","uptime_s":11308},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":292392},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.6,"restarts":0,"service":"db","state":"running","uptime_s":206379},{"commit":null,"cpu_pct":3.01,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":558.2,"restarts":1,"service":"harvester","state":"running","uptime_s":8377},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":26,"service":"lab-api","state":"running","uptime_s":11542},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.3,"restarts":32,"service":"lab-sync","state":"running","uptime_s":11577},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":673.6,"restarts":33,"service":"research","state":"running","uptime_s":10958},{"commit":"a21d6984b525","cpu_pct":2.08,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":0,"service":"trader","state":"running","uptime_s":4960}],"cron":{"lab_ops":{"at":"2026-10-14T04:30:03+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T04:30:04+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-14T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.1},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T04:30:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bb1f6916b596","bundle_pending":null,"lab_bundle":"bb1f6916b596","last_ok":"2026-10-14T04:30:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
