# VPS · 2026-10-13 06:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 42m · restarts 28 · CPU 0.0% · mem 344 MiB of 768 MiB (45%)
- **autoheal** running (healthy) · up 2d 10h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 10h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 7h 8m · restarts 5 · CPU 0.0% · mem 19 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 4h 45m · restarts 22 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 46m · restarts 28 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 4h 45m · restarts 29 · CPU 0.0% · mem 342 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 0.8% · mem 76 MiB of 256 MiB (30%)

## Disk
- data/: 5.19 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ a6c7bb9 (code 3029cde) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-13 06:03 UTC (0m ago) · HEAD last moved 10-13 05:58 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 06:03 UTC (0m ago), exit 0, 1.5 s
- lab_watchdog: last 10-13 06:00 UTC (3m ago), exit 0, 4.7 s
- trader_autodeploy: last 10-13 05:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 06:03 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9490799255a6 · Lab 9490799255a6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 06:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T06:04:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"3029cde","commit":"a6c7bb9","head_moved":"2026-10-13T05:58:01+00:00","last_fetch":"2026-10-13T06:03:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":343.8,"restarts":28,"service":"analyzer","state":"running","uptime_s":16966},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":211571},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.5,"restarts":0,"service":"db","state":"running","uptime_s":125557},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":19.4,"restarts":5,"service":"harvester","state":"running","uptime_s":25688},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":17150},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.4,"restarts":28,"service":"lab-sync","state":"running","uptime_s":17175},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":342.0,"restarts":29,"service":"research","state":"running","uptime_s":17133},{"commit":"1a80d4ccc6b8","cpu_pct":0.75,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.2,"restarts":0,"service":"trader","state":"running","uptime_s":96946}],"cron":{"lab_ops":{"at":"2026-10-13T06:03:03+00:00","exit":0,"seconds":1.5},"lab_watchdog":{"at":"2026-10-13T06:00:07+00:00","exit":0,"seconds":4.7},"trader_autodeploy":{"at":"2026-10-13T05:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.19,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T06:03:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9490799255a6","bundle_pending":null,"lab_bundle":"9490799255a6","last_ok":"2026-10-13T06:03:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
