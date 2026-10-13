# VPS · 2026-10-13 04:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 51m · restarts 28 · CPU 0.0% · mem 354 MiB of 768 MiB (46%)
- **autoheal** running (healthy) · up 2d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 5h 17m · restarts 5 · CPU 150.4% · mem 626 MiB of 1024 MiB (61%)
- **lab-api** running (healthy) · up 2h 54m · restarts 22 · CPU 1.5% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 55m · restarts 28 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 2h 54m · restarts 29 · CPU 0.0% · mem 245 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.3% · mem 74 MiB of 256 MiB (29%)

## Disk
- data/: 5.18 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 056c308 (code 3029cde) · behind main 1 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-13 04:12 UTC (0m ago) · HEAD last moved 10-13 04:09 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 04:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 04:10 UTC (2m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-13 04:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 04:12 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader f27f36353350 · Lab f27f36353350 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 04:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T04:13:02+00:00","checkout":{"behind":1,"branch":"main","changed":3,"code_commit":"3029cde","commit":"056c308","head_moved":"2026-10-13T04:09:17+00:00","last_fetch":"2026-10-13T04:12:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":353.6,"restarts":28,"service":"analyzer","state":"running","uptime_s":10307},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":204912},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.9,"restarts":0,"service":"db","state":"running","uptime_s":118899},{"commit":null,"cpu_pct":150.36,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":626.0,"restarts":5,"service":"harvester","state":"running","uptime_s":19030},{"commit":null,"cpu_pct":1.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":10491},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.3,"restarts":28,"service":"lab-sync","state":"running","uptime_s":10517},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":244.8,"restarts":29,"service":"research","state":"running","uptime_s":10474},{"commit":"1a80d4ccc6b8","cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.2,"restarts":0,"service":"trader","state":"running","uptime_s":90287}],"cron":{"lab_ops":{"at":"2026-10-13T04:12:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T04:10:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-13T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.18,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T04:12:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f27f36353350","bundle_pending":null,"lab_bundle":"f27f36353350","last_ok":"2026-10-13T04:12:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
