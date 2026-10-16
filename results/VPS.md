# VPS · 2026-10-16 20:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 56m · restarts 3 · CPU 0.0% · mem 123 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 6d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 0h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 50m · restarts 5 · CPU 6.7% · mem 385 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 7h 58m · restarts 3 · CPU 0.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 58m · restarts 3 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 7h 56m · restarts 3 · CPU 107.7% · mem 592 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 8h 30m · restarts 0 · CPU 0.8% · mem 163 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 0e96585 (code 2dfbc32) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 20:08 UTC (0m ago) · HEAD last moved 10-16 20:04 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 20:08 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 20:05 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-16 20:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 20:08 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 20:08 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T20:09:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2dfbc32","commit":"0e96585","head_moved":"2026-10-16T20:04:02+00:00","last_fetch":"2026-10-16T20:08:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":123.4,"restarts":3,"service":"analyzer","state":"running","uptime_s":28613},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":521471},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":435458},{"commit":null,"cpu_pct":6.74,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.1,"restarts":5,"service":"harvester","state":"running","uptime_s":3019},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.7,"restarts":3,"service":"lab-api","state":"running","uptime_s":28683},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.2,"restarts":3,"service":"lab-sync","state":"running","uptime_s":28686},{"commit":null,"cpu_pct":107.68,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":592.5,"restarts":3,"service":"research","state":"running","uptime_s":28618},{"commit":"a21d6984b525","cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":162.9,"restarts":0,"service":"trader","state":"running","uptime_s":30616}],"cron":{"lab_ops":{"at":"2026-10-16T20:08:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T20:05:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-16T20:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T20:08:09+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T20:08:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
