# VPS · 2026-10-14 00:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 39m · restarts 30 · CPU 0.0% · mem 383 MiB of 768 MiB (50%)
- **autoheal** running (healthy) · up 3d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 1h 58m · restarts 0 · CPU 95.6% · mem 629 MiB of 1024 MiB (61%)
- **lab-api** running (healthy) · up 10h 40m · restarts 24 · CPU 0.2% · mem 28 MiB of 256 MiB (11%)
- **lab-sync** running · up 10h 40m · restarts 30 · CPU 0.0% · mem 52 MiB of 256 MiB (20%)
- **research** running · up 10h 40m · restarts 31 · CPU 0.0% · mem 230 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 3m · restarts 0 · CPU 0.4% · mem 55 MiB of 256 MiB (22%)

## Disk
- data/: 5.22 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 8abaffd (code 039ff21) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 00:11 UTC (0m ago) · HEAD last moved 10-14 00:09 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer 039ff21 · dashboard 7d3ab9f · lab-api 039ff21 · lab-sync 039ff21 · research 039ff21 · trader 2889125 · main's code 039ff21

## Cron
- lab_ops: last 10-14 00:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 00:10 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-14 00:08 UTC (3m ago), exit 0, 71.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 00:11 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 3334c2d89756 · Lab 3334c2d89756 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 00:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T00:12:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"039ff21","commit":"8abaffd","head_moved":"2026-10-14T00:09:43+00:00","last_fetch":"2026-10-14T00:11:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"039ff21","dashboard":"7d3ab9f","lab-api":"039ff21","lab-sync":"039ff21","research":"039ff21","trader":"2889125"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":382.7,"restarts":30,"service":"analyzer","state":"running","uptime_s":38367},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":276853},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":21.9,"restarts":0,"service":"db","state":"running","uptime_s":190839},{"commit":null,"cpu_pct":95.59,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":628.8,"restarts":0,"service":"harvester","state":"running","uptime_s":7130},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":28.0,"restarts":24,"service":"lab-api","state":"running","uptime_s":38410},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":51.9,"restarts":30,"service":"lab-sync","state":"running","uptime_s":38441},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":229.8,"restarts":31,"service":"research","state":"running","uptime_s":38438},{"commit":"288912543a56","cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":55.3,"restarts":0,"service":"trader","state":"running","uptime_s":231}],"cron":{"lab_ops":{"at":"2026-10-14T00:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T00:10:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-14T00:08:12+00:00","exit":0,"seconds":71.4}},"disk":{"data_gb":5.22,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T00:12:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3334c2d89756","bundle_pending":null,"lab_bundle":"3334c2d89756","last_ok":"2026-10-14T00:11:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
