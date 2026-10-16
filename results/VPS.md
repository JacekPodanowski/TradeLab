# VPS · 2026-10-15 23:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 12m · restarts 7 · CPU 0.0% · mem 565 MiB of 1536 MiB (37%)
- **autoheal** running (healthy) · up 5d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 4h · restarts 0 · CPU 1.2% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 34m · restarts 1 · CPU 10.9% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10h 12m · restarts 7 · CPU 2.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 10h 12m · restarts 7 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 10h 11m · restarts 7 · CPU 0.0% · mem 406 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 12h 40m · restarts 0 · CPU 0.4% · mem 95 MiB of 256 MiB (37%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ ab4afe4 (code 04bd815) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 23:58 UTC (0m ago) · HEAD last moved 10-15 23:46 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 23:58 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-15 23:55 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-15 23:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 23:58 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 3d60640d0d00 · Lab 3d60640d0d00 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 23:58 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T23:59:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"04bd815","commit":"ab4afe4","head_moved":"2026-10-15T23:46:46+00:00","last_fetch":"2026-10-15T23:58:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":564.6,"restarts":7,"service":"analyzer","state":"running","uptime_s":36736},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":448872},{"commit":null,"cpu_pct":1.21,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":362859},{"commit":null,"cpu_pct":10.94,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.8,"restarts":1,"service":"harvester","state":"running","uptime_s":2086},{"commit":null,"cpu_pct":2.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":36735},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.5,"restarts":7,"service":"lab-sync","state":"running","uptime_s":36739},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":405.7,"restarts":7,"service":"research","state":"running","uptime_s":36678},{"commit":"a21d6984b525","cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":95.0,"restarts":0,"service":"trader","state":"running","uptime_s":45653}],"cron":{"lab_ops":{"at":"2026-10-15T23:58:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-15T23:55:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-15T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T23:58:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3d60640d0d00","bundle_pending":null,"lab_bundle":"3d60640d0d00","last_ok":"2026-10-15T23:58:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
