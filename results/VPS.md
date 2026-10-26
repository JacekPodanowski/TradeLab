# VPS · 2026-10-26 08:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 26m · restarts 12 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 16h · restarts 0 · CPU 2.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 26m · restarts 34 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 16h · restarts 0 · CPU 3.2% · mem 25 MiB of 128 MiB (19%)
- **harvester** running · up 2m · restarts 108 · CPU 2.0% · mem 435 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 1h 26m · restarts 12 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 27m · restarts 12 · CPU 0.0% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 1h 26m · restarts 12 · CPU 0.0% · mem 721 MiB of 6144 MiB (12%)
- **trader** running (healthy) · up 3d 22h · restarts 0 · CPU 2.6% · mem 213 MiB of 512 MiB (42%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.9 of 95.8 GB used

## Checkout
- main @ c786e4b (code 10631ff) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 08:56 UTC (0m ago) · HEAD last moved 10-26 08:48 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 10631ff · dashboard 10631ff · lab-api 10631ff · lab-sync 10631ff · research 10631ff · trader efc9857 · main's code 10631ff

## Cron
- lab_ops: last 10-26 08:56 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-26 08:55 UTC (1m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-26 08:07 UTC (49m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 08:56 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 08:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T08:57:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"10631ff","commit":"c786e4b","head_moved":"2026-10-26T08:48:57+00:00","last_fetch":"2026-10-26T08:56:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"10631ff","dashboard":"10631ff","lab-api":"10631ff","lab-sync":"10631ff","research":"10631ff","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":12,"service":"analyzer","state":"running","uptime_s":5169},{"commit":null,"cpu_pct":2.46,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":664300},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":34,"service":"dashboard","state":"running","uptime_s":5193},{"commit":null,"cpu_pct":3.19,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":24.9,"restarts":0,"service":"db","state":"running","uptime_s":664300},{"commit":null,"cpu_pct":2.05,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":435.2,"restarts":108,"service":"harvester","state":"running","uptime_s":164},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.6,"restarts":12,"service":"lab-api","state":"running","uptime_s":5184},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.7,"restarts":12,"service":"lab-sync","state":"running","uptime_s":5228},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":720.7,"restarts":12,"service":"research","state":"running","uptime_s":5204},{"commit":"efc9857b8379","cpu_pct":2.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":213.1,"restarts":0,"service":"trader","state":"running","uptime_s":340515}],"cron":{"lab_ops":{"at":"2026-10-26T08:56:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-26T08:55:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-26T08:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T08:56:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T08:56:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
