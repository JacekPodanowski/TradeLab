# VPS · 2026-10-14 00:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 28m · restarts 30 · CPU 0.0% · mem 454 MiB of 768 MiB (59%)
- **autoheal** running (healthy) · up 3d 4h · restarts 0 · CPU 4.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 4h · restarts 0 · CPU 10.2% · mem 20 MiB of 320 MiB (6%)
- **harvester** running · up 1h 47m · restarts 0 · CPU 49.4% · mem 461 MiB of 1024 MiB (45%)
- **lab-api** running (healthy) · up 10h 29m · restarts 24 · CPU 0.3% · mem 82 MiB of 256 MiB (32%)
- **lab-sync** running · up 10h 29m · restarts 30 · CPU 0.0% · mem 77 MiB of 256 MiB (30%)
- **research** running · up 10h 29m · restarts 31 · CPU 104.2% · mem 1172 MiB of 5632 MiB (21%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 0.5% · mem 79 MiB of 256 MiB (31%)

## Disk
- data/: 5.22 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.5 of 95.8 GB used

## Checkout
- main @ 2889125 (code 039ff21) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-14 00:00 UTC (0m ago) · HEAD last moved 10-13 23:54 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 039ff21 · dashboard 7d3ab9f · lab-api 039ff21 · lab-sync 039ff21 · research 039ff21 · trader 1a80d4c · main's code 039ff21

## Cron
- lab_ops: last 10-14 00:00 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-14 00:00 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-13 23:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 00:00 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 3334c2d89756 · Lab 3334c2d89756 · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-14 00:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T00:01:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"039ff21","commit":"2889125","head_moved":"2026-10-13T23:54:05+00:00","last_fetch":"2026-10-14T00:00:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"039ff21","dashboard":"7d3ab9f","lab-api":"039ff21","lab-sync":"039ff21","research":"039ff21","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":453.8,"restarts":30,"service":"analyzer","state":"running","uptime_s":37709},{"commit":null,"cpu_pct":4.05,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":276194},{"commit":null,"cpu_pct":10.19,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":20.2,"restarts":0,"service":"db","state":"running","uptime_s":190181},{"commit":null,"cpu_pct":49.35,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":460.8,"restarts":0,"service":"harvester","state":"running","uptime_s":6471},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":82.3,"restarts":24,"service":"lab-api","state":"running","uptime_s":37752},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":77.4,"restarts":30,"service":"lab-sync","state":"running","uptime_s":37782},{"commit":null,"cpu_pct":104.24,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1172.5,"restarts":31,"service":"research","state":"running","uptime_s":37780},{"commit":"1a80d4ccc6b8","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.6,"restarts":0,"service":"trader","state":"running","uptime_s":161569}],"cron":{"lab_ops":{"at":"2026-10-14T00:00:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-14T00:00:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-13T23:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.22,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.5},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T00:00:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3334c2d89756","bundle_pending":null,"lab_bundle":"3334c2d89756","last_ok":"2026-10-14T00:00:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
