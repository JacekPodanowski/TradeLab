# VPS · 2026-10-14 12:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 43m · restarts 32 · CPU 0.0% · mem 489 MiB of 768 MiB (64%)
- **autoheal** running (healthy) · up 3d 16h · restarts 0 · CPU 9.1% · mem 8 MiB of 64 MiB (12%)
- **db** running (healthy) · up 2d 16h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 41m · restarts 5 · CPU 6.2% · mem 449 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 10h 47m · restarts 26 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10h 47m · restarts 32 · CPU 0.0% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 10h 37m · restarts 33 · CPU 0.0% · mem 388 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 8h 57m · restarts 0 · CPU 1.1% · mem 70 MiB of 256 MiB (27%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 4984649 (code 197f6ef) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 12:05 UTC (0m ago) · HEAD last moved 10-14 11:59 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 12:05 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 12:05 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-14 11:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 12:05 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader f40b5b483689 · Lab f40b5b483689 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 12:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (19×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T12:06:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"197f6ef","commit":"4984649","head_moved":"2026-10-14T11:59:09+00:00","last_fetch":"2026-10-14T12:05:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":489.0,"restarts":32,"service":"analyzer","state":"running","uptime_s":38609},{"commit":null,"cpu_pct":9.09,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":319692},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.8,"restarts":0,"service":"db","state":"running","uptime_s":233679},{"commit":null,"cpu_pct":6.23,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":449.3,"restarts":5,"service":"harvester","state":"running","uptime_s":2510},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.9,"restarts":26,"service":"lab-api","state":"running","uptime_s":38842},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.7,"restarts":32,"service":"lab-sync","state":"running","uptime_s":38878},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":388.0,"restarts":33,"service":"research","state":"running","uptime_s":38258},{"commit":"a21d6984b525","cpu_pct":1.08,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.7,"restarts":0,"service":"trader","state":"running","uptime_s":32261}],"cron":{"lab_ops":{"at":"2026-10-14T12:05:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T12:05:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-14T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{"tradelab-research":{"count":19,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T12:05:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f40b5b483689","bundle_pending":null,"lab_bundle":"f40b5b483689","last_ok":"2026-10-14T12:05:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
