# VPS · 2026-10-16 20:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 17m · restarts 3 · CPU 0.0% · mem 123 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 6d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 1h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 11m · restarts 5 · CPU 2.8% · mem 391 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 8h 19m · restarts 3 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 8h 19m · restarts 3 · CPU 0.0% · mem 109 MiB of 256 MiB (43%)
- **research** running · up 8h 18m · restarts 3 · CPU 0.0% · mem 584 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 8h 51m · restarts 0 · CPU 1.0% · mem 163 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ fcb9bc6 (code 2dfbc32) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 20:29 UTC (0m ago) · HEAD last moved 10-16 20:19 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 20:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 20:30 UTC (-1m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-16 20:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 20:29 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 20:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T20:30:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2dfbc32","commit":"fcb9bc6","head_moved":"2026-10-16T20:19:49+00:00","last_fetch":"2026-10-16T20:29:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":122.6,"restarts":3,"service":"analyzer","state":"running","uptime_s":29877},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":522735},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":436721},{"commit":null,"cpu_pct":2.83,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.7,"restarts":5,"service":"harvester","state":"running","uptime_s":4283},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.7,"restarts":3,"service":"lab-api","state":"running","uptime_s":29947},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.9,"restarts":3,"service":"lab-sync","state":"running","uptime_s":29949},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":583.7,"restarts":3,"service":"research","state":"running","uptime_s":29881},{"commit":"a21d6984b525","cpu_pct":1.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":162.9,"restarts":0,"service":"trader","state":"running","uptime_s":31879}],"cron":{"lab_ops":{"at":"2026-10-16T20:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T20:30:07+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-16T20:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T20:29:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T20:29:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
