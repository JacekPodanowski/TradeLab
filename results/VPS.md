# VPS · 2026-10-13 00:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 27 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 1h 46m · restarts 5 · CPU 4.9% · mem 558 MiB of 1024 MiB (54%)
- **lab-api** running (healthy) · up 21m · restarts 21 · CPU 3.1% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 27 · CPU 0.0% · mem 76 MiB of 256 MiB (29%)
- **research** running · up 21m · restarts 28 · CPU 220.5% · mem 860 MiB of 5632 MiB (15%)
- **trader** running (healthy) · up 21h 33m · restarts 0 · CPU 0.2% · mem 43 MiB of 256 MiB (17%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ a3515ec (code 7d22e14) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-13 00:41 UTC (0m ago) · HEAD last moved 10-13 00:36 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 7d22e14 · dashboard 7d3ab9f · lab-api 7d22e14 · lab-sync 7d22e14 · research 7d22e14 · trader 1a80d4c · main's code 7d22e14

## Cron
- lab_ops: last 10-13 00:41 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 00:40 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-13 00:07 UTC (34m ago), exit 0, 4.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 00:41 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 72c1c0a59c3b · Lab 72c1c0a59c3b · the same

## Research
- ON (default: default on) · queue 143 task(s), about 0.0 h · status 10-13 00:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-13T00:42:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"7d22e14","commit":"a3515ec","head_moved":"2026-10-13T00:36:10+00:00","last_fetch":"2026-10-13T00:41:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7d22e14","dashboard":"7d3ab9f","lab-api":"7d22e14","lab-sync":"7d22e14","research":"7d22e14","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":27,"service":"analyzer","state":"running","uptime_s":1252},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":192253},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.0,"restarts":0,"service":"db","state":"running","uptime_s":106240},{"commit":null,"cpu_pct":4.87,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":557.5,"restarts":5,"service":"harvester","state":"running","uptime_s":6371},{"commit":null,"cpu_pct":3.1,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":21,"service":"lab-api","state":"running","uptime_s":1265},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":75.5,"restarts":27,"service":"lab-sync","state":"running","uptime_s":1293},{"commit":null,"cpu_pct":220.48,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":859.5,"restarts":28,"service":"research","state":"running","uptime_s":1274},{"commit":"1a80d4ccc6b8","cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":43.2,"restarts":0,"service":"trader","state":"running","uptime_s":77628}],"cron":{"lab_ops":{"at":"2026-10-13T00:41:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T00:40:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-13T00:07:05+00:00","exit":0,"seconds":4.4}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":143,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T00:42:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"72c1c0a59c3b","bundle_pending":null,"lab_bundle":"72c1c0a59c3b","last_ok":"2026-10-13T00:41:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
