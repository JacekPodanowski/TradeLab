# VPS · 2026-10-14 02:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 11m · restarts 32 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 7h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 7h · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 22m · restarts 1 · CPU 0.0% · mem 44 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 1h 15m · restarts 26 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 15m · restarts 32 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 1h 5m · restarts 33 · CPU 0.1% · mem 1414 MiB of 5632 MiB (25%)
- **trader** running (healthy) · up 1h 25m · restarts 0 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 7bfebc2 (code 197f6ef) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-14 02:33 UTC (0m ago) · HEAD last moved 10-14 02:21 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader 611c5c7 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 02:33 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-14 02:30 UTC (4m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-14 02:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 02:33 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader f3eb724480df · Lab f3eb724480df · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 02:34 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T02:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"197f6ef","commit":"7bfebc2","head_moved":"2026-10-14T02:21:03+00:00","last_fetch":"2026-10-14T02:33:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"611c5c7"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":32,"service":"analyzer","state":"running","uptime_s":4289},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":285372},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.5,"restarts":0,"service":"db","state":"running","uptime_s":199359},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":43.6,"restarts":1,"service":"harvester","state":"running","uptime_s":1358},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":26,"service":"lab-api","state":"running","uptime_s":4522},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.6,"restarts":32,"service":"lab-sync","state":"running","uptime_s":4558},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1414.1,"restarts":33,"service":"research","state":"running","uptime_s":3939},{"commit":"611c5c7eff18","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":0,"service":"trader","state":"running","uptime_s":5140}],"cron":{"lab_ops":{"at":"2026-10-14T02:33:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-14T02:30:01+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-14T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T02:34:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f3eb724480df","bundle_pending":null,"lab_bundle":"f3eb724480df","last_ok":"2026-10-14T02:33:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
