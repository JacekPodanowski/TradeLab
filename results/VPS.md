# VPS · 2026-10-14 01:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16m · restarts 32 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 6h · restarts 0 · CPU 3.1% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 6h · restarts 0 · CPU 3.1% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 3h 25m · restarts 0 · CPU 0.0% · mem 118 MiB of 1024 MiB (12%)
- **lab-api** running (healthy) · up 20m · restarts 26 · CPU 0.7% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 20m · restarts 32 · CPU 0.0% · mem 81 MiB of 256 MiB (32%)
- **research** running · up 10m · restarts 33 · CPU 225.6% · mem 3918 MiB of 5632 MiB (70%)
- **trader** running (healthy) · up 30m · restarts 0 · CPU 0.2% · mem 58 MiB of 256 MiB (23%)

## Disk
- data/: 5.27 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 718a474 (code 197f6ef) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-14 01:38 UTC (0m ago) · HEAD last moved 10-14 01:33 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader 611c5c7 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 01:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 01:35 UTC (4m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-14 01:08 UTC (30m ago), exit 0, 81.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 01:38 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader c876c2bc4326 · Lab c876c2bc4326 · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-14 01:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T01:39:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"197f6ef","commit":"718a474","head_moved":"2026-10-14T01:33:58+00:00","last_fetch":"2026-10-14T01:38:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"611c5c7"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":32,"service":"analyzer","state":"running","uptime_s":989},{"commit":null,"cpu_pct":3.09,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":282072},{"commit":null,"cpu_pct":3.06,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.1,"restarts":0,"service":"db","state":"running","uptime_s":196059},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":118.2,"restarts":0,"service":"harvester","state":"running","uptime_s":12350},{"commit":null,"cpu_pct":0.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.3,"restarts":26,"service":"lab-api","state":"running","uptime_s":1222},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":81.1,"restarts":32,"service":"lab-sync","state":"running","uptime_s":1258},{"commit":null,"cpu_pct":225.64,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3917.8,"restarts":33,"service":"research","state":"running","uptime_s":638},{"commit":"611c5c7eff18","cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":57.8,"restarts":0,"service":"trader","state":"running","uptime_s":1840}],"cron":{"lab_ops":{"at":"2026-10-14T01:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T01:35:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-14T01:08:23+00:00","exit":0,"seconds":81.3}},"disk":{"data_gb":5.27,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T01:38:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c876c2bc4326","bundle_pending":null,"lab_bundle":"c876c2bc4326","last_ok":"2026-10-14T01:38:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
