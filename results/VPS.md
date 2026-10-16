# VPS · 2026-10-16 19:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 34m · restarts 3 · CPU 0.0% · mem 123 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 6d 0h · restarts 0 · CPU 12.1% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 0h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 28m · restarts 5 · CPU 14.3% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 7h 36m · restarts 3 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 36m · restarts 3 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 7h 34m · restarts 3 · CPU 0.0% · mem 592 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 8h 8m · restarts 0 · CPU 0.9% · mem 163 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 0b06017 (code 2dfbc32) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 19:46 UTC (0m ago) · HEAD last moved 10-16 19:32 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 19:46 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-16 19:45 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-16 19:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 19:46 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 19:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T19:47:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2dfbc32","commit":"0b06017","head_moved":"2026-10-16T19:32:32+00:00","last_fetch":"2026-10-16T19:46:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":123.4,"restarts":3,"service":"analyzer","state":"running","uptime_s":27294},{"commit":null,"cpu_pct":12.05,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":520151},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":434138},{"commit":null,"cpu_pct":14.27,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.5,"restarts":5,"service":"harvester","state":"running","uptime_s":1699},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.7,"restarts":3,"service":"lab-api","state":"running","uptime_s":27363},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":27366},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":592.3,"restarts":3,"service":"research","state":"running","uptime_s":27298},{"commit":"a21d6984b525","cpu_pct":0.88,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":162.8,"restarts":0,"service":"trader","state":"running","uptime_s":29296}],"cron":{"lab_ops":{"at":"2026-10-16T19:46:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-16T19:45:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-16T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T19:46:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T19:46:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
