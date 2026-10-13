# VPS · 2026-10-13 13:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 30 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 18h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 18h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 14h 57m · restarts 5 · CPU 5.2% · mem 578 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 21m · restarts 24 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 30 · CPU 0.0% · mem 73 MiB of 256 MiB (28%)
- **research** running · up 21m · restarts 31 · CPU 0.0% · mem 143 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 1.6% · mem 76 MiB of 256 MiB (30%)

## Disk
- data/: 5.21 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 4ae27a9 (code 039ff21) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-13 13:52 UTC (0m ago) · HEAD last moved 10-13 13:47 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 039ff21 · dashboard 7d3ab9f · lab-api 039ff21 · lab-sync 039ff21 · research 039ff21 · trader 1a80d4c · main's code 039ff21

## Cron
- lab_ops: last 10-13 13:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 13:50 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-13 13:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 13:52 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 8af155e0ab28 · Lab 8af155e0ab28 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 13:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-13T13:53:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"039ff21","commit":"4ae27a9","head_moved":"2026-10-13T13:47:08+00:00","last_fetch":"2026-10-13T13:52:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"039ff21","dashboard":"7d3ab9f","lab-api":"039ff21","lab-sync":"039ff21","research":"039ff21","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":30,"service":"analyzer","state":"running","uptime_s":1227},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":239712},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.2,"restarts":0,"service":"db","state":"running","uptime_s":153699},{"commit":null,"cpu_pct":5.17,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":577.8,"restarts":5,"service":"harvester","state":"running","uptime_s":53830},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.3,"restarts":24,"service":"lab-api","state":"running","uptime_s":1270},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":72.9,"restarts":30,"service":"lab-sync","state":"running","uptime_s":1301},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":142.7,"restarts":31,"service":"research","state":"running","uptime_s":1298},{"commit":"1a80d4ccc6b8","cpu_pct":1.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.3,"restarts":0,"service":"trader","state":"running","uptime_s":125087}],"cron":{"lab_ops":{"at":"2026-10-13T13:52:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T13:50:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-13T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.21,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T13:52:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8af155e0ab28","bundle_pending":null,"lab_bundle":"8af155e0ab28","last_ok":"2026-10-13T13:52:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
