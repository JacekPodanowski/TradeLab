# VPS · 2026-10-13 10:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 43m · restarts 28 · CPU 0.0% · mem 428 MiB of 768 MiB (56%)
- **autoheal** running (healthy) · up 2d 14h · restarts 0 · CPU 15.6% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 14h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 11h 9m · restarts 5 · CPU 0.0% · mem 19 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 8h 46m · restarts 22 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 8h 47m · restarts 28 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 8h 46m · restarts 29 · CPU 0.0% · mem 365 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 1d 6h · restarts 0 · CPU 0.5% · mem 75 MiB of 256 MiB (29%)

## Disk
- data/: 5.19 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 59b59fe (code 3029cde) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-13 10:04 UTC (0m ago) · HEAD last moved 10-13 09:51 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 10:04 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-13 10:05 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-13 09:07 UTC (57m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 10:04 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9490799255a6 · Lab 9490799255a6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 10:05 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T10:05:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"3029cde","commit":"59b59fe","head_moved":"2026-10-13T09:51:53+00:00","last_fetch":"2026-10-13T10:04:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":428.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":31427},{"commit":null,"cpu_pct":15.63,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":226032},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.9,"restarts":0,"service":"db","state":"running","uptime_s":140019},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":19.4,"restarts":5,"service":"harvester","state":"running","uptime_s":40150},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":22,"service":"lab-api","state":"running","uptime_s":31612},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.4,"restarts":28,"service":"lab-sync","state":"running","uptime_s":31637},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":364.7,"restarts":29,"service":"research","state":"running","uptime_s":31594},{"commit":"1a80d4ccc6b8","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.8,"restarts":0,"service":"trader","state":"running","uptime_s":111407}],"cron":{"lab_ops":{"at":"2026-10-13T10:04:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-13T10:05:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-13T09:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":5.19,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T10:05:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9490799255a6","bundle_pending":null,"lab_bundle":"9490799255a6","last_ok":"2026-10-13T10:04:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
