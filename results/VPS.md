# VPS · 2026-10-16 21:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 1m · restarts 3 · CPU 0.0% · mem 123 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 6d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 2h · restarts 0 · CPU 4.3% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 55m · restarts 5 · CPU 8.5% · mem 389 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 9h 3m · restarts 3 · CPU 0.6% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 9h 3m · restarts 3 · CPU 0.0% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 9h 1m · restarts 3 · CPU 0.0% · mem 583 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 9h 35m · restarts 0 · CPU 2.2% · mem 163 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ cdf00ab (code 2dfbc32) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 21:13 UTC (0m ago) · HEAD last moved 10-16 21:07 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 21:13 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-16 21:10 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-16 21:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 21:13 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 21:13 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T21:14:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2dfbc32","commit":"cdf00ab","head_moved":"2026-10-16T21:07:19+00:00","last_fetch":"2026-10-16T21:13:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":122.6,"restarts":3,"service":"analyzer","state":"running","uptime_s":32513},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":525371},{"commit":null,"cpu_pct":4.26,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":439358},{"commit":null,"cpu_pct":8.54,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":389.2,"restarts":5,"service":"harvester","state":"running","uptime_s":6919},{"commit":null,"cpu_pct":0.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.8,"restarts":3,"service":"lab-api","state":"running","uptime_s":32583},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":32586},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":582.7,"restarts":3,"service":"research","state":"running","uptime_s":32518},{"commit":"a21d6984b525","cpu_pct":2.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":163.0,"restarts":0,"service":"trader","state":"running","uptime_s":34516}],"cron":{"lab_ops":{"at":"2026-10-16T21:13:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-16T21:10:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-16T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T21:13:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T21:13:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
