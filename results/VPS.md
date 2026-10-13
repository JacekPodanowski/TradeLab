# VPS · 2026-10-13 13:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 29 · CPU 0.0% · mem 50 MiB of 768 MiB (7%)
- **autoheal** running (healthy) · up 2d 18h · restarts 0 · CPU 9.9% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 18h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 14h 30m · restarts 5 · CPU 20.2% · mem 578 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 10m · restarts 23 · CPU 0.9% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 29 · CPU 139.3% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 10m · restarts 30 · CPU 90.9% · mem 127 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 1.6% · mem 76 MiB of 256 MiB (30%)

## Disk
- data/: 5.21 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 0406fa4 (code 45d6ce3) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-13 13:25 UTC (0m ago) · HEAD last moved 10-13 13:20 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 45d6ce3 · dashboard 7d3ab9f · lab-api 45d6ce3 · lab-sync 45d6ce3 · research 45d6ce3 · trader 1a80d4c · main's code 45d6ce3

## Cron
- lab_ops: last 10-13 13:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 13:25 UTC (1m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-13 13:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 13:26 UTC (-1m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 8af155e0ab28 · Lab 8af155e0ab28 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 13:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:21:51 UTC (21×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-13T13:26:03+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"45d6ce3","commit":"0406fa4","head_moved":"2026-10-13T13:20:53+00:00","last_fetch":"2026-10-13T13:25:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"45d6ce3","dashboard":"7d3ab9f","lab-api":"45d6ce3","lab-sync":"45d6ce3","research":"45d6ce3","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":50.5,"restarts":29,"service":"analyzer","state":"running","uptime_s":512},{"commit":null,"cpu_pct":9.93,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":238092},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.3,"restarts":0,"service":"db","state":"running","uptime_s":152079},{"commit":null,"cpu_pct":20.18,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":577.5,"restarts":5,"service":"harvester","state":"running","uptime_s":52210},{"commit":null,"cpu_pct":0.88,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":23,"service":"lab-api","state":"running","uptime_s":616},{"commit":null,"cpu_pct":139.28,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.1,"restarts":29,"service":"lab-sync","state":"running","uptime_s":634},{"commit":null,"cpu_pct":90.89,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":127.0,"restarts":30,"service":"research","state":"running","uptime_s":631},{"commit":"1a80d4ccc6b8","cpu_pct":1.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.3,"restarts":0,"service":"trader","state":"running","uptime_s":123467}],"cron":{"lab_ops":{"at":"2026-10-13T13:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T13:25:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-13T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.21,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{"tradelab-research":{"count":21,"last":"2026-10-13 13:21:51","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T13:25:23+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8af155e0ab28","bundle_pending":null,"lab_bundle":"8af155e0ab28","last_ok":"2026-10-13T13:26:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
