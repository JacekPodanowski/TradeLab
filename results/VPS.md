# VPS · 2026-10-14 15:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 44m · restarts 34 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 20h · restarts 0 · CPU 6.2% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 20h · restarts 0 · CPU 0.0% · mem 27 MiB of 320 MiB (9%)
- **harvester** running · up 1h 8m · restarts 7 · CPU 14.6% · mem 420 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 1h 48m · restarts 28 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 49m · restarts 34 · CPU 0.0% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 1h 48m · restarts 35 · CPU 0.1% · mem 1661 MiB of 5632 MiB (29%)
- **trader** running (healthy) · up 12h 24m · restarts 0 · CPU 0.3% · mem 95 MiB of 256 MiB (37%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ c010f69 (code 7397f8a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-14 15:32 UTC (0m ago) · HEAD last moved 10-14 15:17 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 15:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 15:30 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-14 15:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 15:32 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 15:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T15:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7397f8a","commit":"c010f69","head_moved":"2026-10-14T15:17:47+00:00","last_fetch":"2026-10-14T15:32:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":34,"service":"analyzer","state":"running","uptime_s":6283},{"commit":null,"cpu_pct":6.16,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":332111},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.4,"restarts":0,"service":"db","state":"running","uptime_s":246098},{"commit":null,"cpu_pct":14.58,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":419.8,"restarts":7,"service":"harvester","state":"running","uptime_s":4123},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":28,"service":"lab-api","state":"running","uptime_s":6517},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.1,"restarts":34,"service":"lab-sync","state":"running","uptime_s":6557},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1660.9,"restarts":35,"service":"research","state":"running","uptime_s":6501},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.8,"restarts":0,"service":"trader","state":"running","uptime_s":44680}],"cron":{"lab_ops":{"at":"2026-10-14T15:32:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T15:30:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-14T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T15:32:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T15:32:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
