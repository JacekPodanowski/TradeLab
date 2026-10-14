# VPS · 2026-10-14 10:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 49m · restarts 32 · CPU 0.0% · mem 469 MiB of 768 MiB (61%)
- **autoheal** running (healthy) · up 3d 14h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 15h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 48m · restarts 4 · CPU 6.2% · mem 388 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 8h 53m · restarts 26 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 8h 53m · restarts 32 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 8h 43m · restarts 33 · CPU 0.1% · mem 383 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 7h 3m · restarts 0 · CPU 0.8% · mem 70 MiB of 256 MiB (27%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ bd30729 (code 197f6ef) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 10:11 UTC (0m ago) · HEAD last moved 10-14 10:11 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 10:11 UTC (0m ago), exit 0, 1.4 s
- lab_watchdog: last 10-14 10:10 UTC (1m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-14 10:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 10:11 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader bb1f6916b596 · Lab bb1f6916b596 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 10:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T10:12:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"197f6ef","commit":"bd30729","head_moved":"2026-10-14T10:11:42+00:00","last_fetch":"2026-10-14T10:11:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":469.4,"restarts":32,"service":"analyzer","state":"running","uptime_s":31767},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":312851},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.8,"restarts":0,"service":"db","state":"running","uptime_s":226837},{"commit":null,"cpu_pct":6.17,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":388.5,"restarts":4,"service":"harvester","state":"running","uptime_s":2933},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.4,"restarts":26,"service":"lab-api","state":"running","uptime_s":32001},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.3,"restarts":32,"service":"lab-sync","state":"running","uptime_s":32036},{"commit":null,"cpu_pct":0.14,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":383.0,"restarts":33,"service":"research","state":"running","uptime_s":31417},{"commit":"a21d6984b525","cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.7,"restarts":0,"service":"trader","state":"running","uptime_s":25419}],"cron":{"lab_ops":{"at":"2026-10-14T10:11:03+00:00","exit":0,"seconds":1.4},"lab_watchdog":{"at":"2026-10-14T10:10:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-14T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T10:11:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bb1f6916b596","bundle_pending":null,"lab_bundle":"bb1f6916b596","last_ok":"2026-10-14T10:11:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
