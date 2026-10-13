# VPS · 2026-10-13 05:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 58m · restarts 28 · CPU 0.0% · mem 347 MiB of 768 MiB (45%)
- **autoheal** running (healthy) · up 2d 10h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 10h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 6h 24m · restarts 5 · CPU 0.0% · mem 19 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 4h 1m · restarts 22 · CPU 2.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 2m · restarts 28 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 4h 1m · restarts 29 · CPU 0.0% · mem 333 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 12.0% · mem 76 MiB of 256 MiB (30%)

## Disk
- data/: 5.19 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 3abe2f6 (code 3029cde) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-13 05:19 UTC (0m ago) · HEAD last moved 10-13 05:11 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 05:19 UTC (0m ago), exit 0, 1.7 s
- lab_watchdog: last 10-13 05:20 UTC (-1m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-13 05:07 UTC (12m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 05:19 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 9490799255a6 · Lab 9490799255a6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 05:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T05:20:01+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"3029cde","commit":"3abe2f6","head_moved":"2026-10-13T05:11:30+00:00","last_fetch":"2026-10-13T05:19:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":346.8,"restarts":28,"service":"analyzer","state":"running","uptime_s":14326},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":208931},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.5,"restarts":0,"service":"db","state":"running","uptime_s":122918},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":19.4,"restarts":5,"service":"harvester","state":"running","uptime_s":23049},{"commit":null,"cpu_pct":2.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":14511},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.8,"restarts":28,"service":"lab-sync","state":"running","uptime_s":14536},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":333.4,"restarts":29,"service":"research","state":"running","uptime_s":14493},{"commit":"1a80d4ccc6b8","cpu_pct":12.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.1,"restarts":0,"service":"trader","state":"running","uptime_s":94306}],"cron":{"lab_ops":{"at":"2026-10-13T05:19:03+00:00","exit":0,"seconds":1.7},"lab_watchdog":{"at":"2026-10-13T05:20:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-13T05:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.19,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T05:19:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9490799255a6","bundle_pending":null,"lab_bundle":"9490799255a6","last_ok":"2026-10-13T05:19:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
