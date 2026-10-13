# VPS · 2026-10-13 07:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 31m · restarts 28 · CPU 0.0% · mem 462 MiB of 768 MiB (60%)
- **autoheal** running (healthy) · up 2d 12h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 12h · restarts 0 · CPU 4.1% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 8h 57m · restarts 5 · CPU 0.0% · mem 19 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 6h 34m · restarts 22 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 6h 35m · restarts 28 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 6h 34m · restarts 29 · CPU 0.0% · mem 354 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 1d 4h · restarts 0 · CPU 0.4% · mem 76 MiB of 256 MiB (30%)

## Disk
- data/: 5.19 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ bd2989a (code 3029cde) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-13 07:52 UTC (0m ago) · HEAD last moved 10-13 07:47 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 07:52 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-13 07:50 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-13 07:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 07:52 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9490799255a6 · Lab 9490799255a6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 07:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T07:53:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"3029cde","commit":"bd2989a","head_moved":"2026-10-13T07:47:07+00:00","last_fetch":"2026-10-13T07:52:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":461.9,"restarts":28,"service":"analyzer","state":"running","uptime_s":23508},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":218112},{"commit":null,"cpu_pct":4.14,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":23.1,"restarts":0,"service":"db","state":"running","uptime_s":132099},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":19.4,"restarts":5,"service":"harvester","state":"running","uptime_s":32230},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.0,"restarts":22,"service":"lab-api","state":"running","uptime_s":23692},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.0,"restarts":28,"service":"lab-sync","state":"running","uptime_s":23717},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":354.2,"restarts":29,"service":"research","state":"running","uptime_s":23674},{"commit":"1a80d4ccc6b8","cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.8,"restarts":0,"service":"trader","state":"running","uptime_s":103487}],"cron":{"lab_ops":{"at":"2026-10-13T07:52:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-13T07:50:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-13T07:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.19,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T07:52:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9490799255a6","bundle_pending":null,"lab_bundle":"9490799255a6","last_ok":"2026-10-13T07:52:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
