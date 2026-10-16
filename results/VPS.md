# VPS · 2026-10-16 22:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 56m · restarts 3 · CPU 0.0% · mem 123 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 6d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 2h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 49m · restarts 6 · CPU 1.8% · mem 382 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 9h 58m · restarts 3 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 9h 58m · restarts 3 · CPU 57.3% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 9h 56m · restarts 3 · CPU 0.0% · mem 580 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 10h 30m · restarts 0 · CPU 0.6% · mem 165 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ b511a80 (code 2dfbc32) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 22:08 UTC (0m ago) · HEAD last moved 10-16 21:54 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 22:08 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 22:05 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-16 22:07 UTC (2m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 22:09 UTC (-1m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 22:08 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T22:09:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2dfbc32","commit":"b511a80","head_moved":"2026-10-16T21:54:31+00:00","last_fetch":"2026-10-16T22:08:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":122.6,"restarts":3,"service":"analyzer","state":"running","uptime_s":35813},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":528671},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.0,"restarts":0,"service":"db","state":"running","uptime_s":442658},{"commit":null,"cpu_pct":1.83,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":382.1,"restarts":6,"service":"harvester","state":"running","uptime_s":2953},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":35883},{"commit":null,"cpu_pct":57.31,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":35886},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":580.0,"restarts":3,"service":"research","state":"running","uptime_s":35818},{"commit":"a21d6984b525","cpu_pct":0.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":164.8,"restarts":0,"service":"trader","state":"running","uptime_s":37816}],"cron":{"lab_ops":{"at":"2026-10-16T22:08:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T22:05:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-16T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T22:08:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T22:09:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
