# VPS · 2026-10-14 01:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 32 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 6h · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 3h 14m · restarts 0 · CPU 0.0% · mem 118 MiB of 1024 MiB (12%)
- **lab-api** running (healthy) · up 9m · restarts 26 · CPU 0.5% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 9m · restarts 32 · CPU 0.0% · mem 79 MiB of 256 MiB (31%)
- **research** running · up 1h 3m · restarts 32 · CPU 99.5% · mem 3842 MiB of 5632 MiB (68%)
- **trader** running (healthy) · up 19m · restarts 0 · CPU 3.1% · mem 58 MiB of 256 MiB (23%)

## Disk
- data/: 5.22 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ ace681b (code 197f6ef) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-14 01:28 UTC (0m ago) · HEAD last moved 10-14 01:18 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research aeefef8 · trader 611c5c7 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 01:27 UTC (1m ago), exit 0, 2.1 s
- lab_watchdog: last 10-14 01:25 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-14 01:08 UTC (19m ago), exit 0, 81.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 01:27 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader c876c2bc4326 · Lab c876c2bc4326 · the same

## Research
- ON (default: default on) · queue 76 task(s), about 0.0 h · status 10-14 01:18 UTC (9m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T01:28:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"197f6ef","commit":"ace681b","head_moved":"2026-10-14T01:18:16+00:00","last_fetch":"2026-10-14T01:28:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"aeefef8","trader":"611c5c7"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":32,"service":"analyzer","state":"running","uptime_s":330},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":281414},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.1,"restarts":0,"service":"db","state":"running","uptime_s":195401},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":118.2,"restarts":0,"service":"harvester","state":"running","uptime_s":11691},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.3,"restarts":26,"service":"lab-api","state":"running","uptime_s":564},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":78.9,"restarts":32,"service":"lab-sync","state":"running","uptime_s":599},{"commit":null,"cpu_pct":99.45,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3842.0,"restarts":32,"service":"research","state":"running","uptime_s":3792},{"commit":"611c5c7eff18","cpu_pct":3.09,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":57.8,"restarts":0,"service":"trader","state":"running","uptime_s":1181}],"cron":{"lab_ops":{"at":"2026-10-14T01:27:03+00:00","exit":0,"seconds":2.1},"lab_watchdog":{"at":"2026-10-14T01:25:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-14T01:08:23+00:00","exit":0,"seconds":81.3}},"disk":{"data_gb":5.22,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":76,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T01:18:20+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c876c2bc4326","bundle_pending":null,"lab_bundle":"c876c2bc4326","last_ok":"2026-10-14T01:27:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
