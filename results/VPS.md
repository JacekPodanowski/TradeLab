# VPS · 2026-10-14 14:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16m · restarts 34 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 18h · restarts 0 · CPU 5.1% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 18h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 40m · restarts 6 · CPU 18.2% · mem 401 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 20m · restarts 28 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 34 · CPU 0.0% · mem 74 MiB of 256 MiB (29%)
- **research** running · up 20m · restarts 35 · CPU 233.4% · mem 921 MiB of 5632 MiB (16%)
- **trader** running (healthy) · up 10h 56m · restarts 0 · CPU 0.3% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.33 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ afab201 (code 7397f8a) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-14 14:04 UTC (0m ago) · HEAD last moved 10-14 13:59 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 14:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 14:05 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-14 13:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 14:04 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 36 task(s), about 0.0 h · status 10-14 14:05 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T14:05:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"7397f8a","commit":"afab201","head_moved":"2026-10-14T13:59:36+00:00","last_fetch":"2026-10-14T14:04:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":34,"service":"analyzer","state":"running","uptime_s":1004},{"commit":null,"cpu_pct":5.1,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":326833},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.6,"restarts":0,"service":"db","state":"running","uptime_s":240819},{"commit":null,"cpu_pct":18.2,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":400.9,"restarts":6,"service":"harvester","state":"running","uptime_s":6048},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":28,"service":"lab-api","state":"running","uptime_s":1238},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":74.4,"restarts":34,"service":"lab-sync","state":"running","uptime_s":1278},{"commit":null,"cpu_pct":233.43,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":921.3,"restarts":35,"service":"research","state":"running","uptime_s":1222},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":97.2,"restarts":0,"service":"trader","state":"running","uptime_s":39401}],"cron":{"lab_ops":{"at":"2026-10-14T14:04:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T14:05:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-14T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.33,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":36,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T14:05:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T14:04:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
