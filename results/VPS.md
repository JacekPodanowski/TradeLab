# VPS · 2026-10-14 15:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 11m · restarts 34 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 19h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 19h · restarts 0 · CPU 4.1% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 35m · restarts 7 · CPU 12.8% · mem 399 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 1h 15m · restarts 28 · CPU 0.5% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 16m · restarts 34 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 1h 15m · restarts 35 · CPU 0.1% · mem 1648 MiB of 5632 MiB (29%)
- **trader** running (healthy) · up 11h 51m · restarts 0 · CPU 51.7% · mem 95 MiB of 256 MiB (37%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 77006d5 (code 7397f8a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 15:00 UTC (-1m ago) · HEAD last moved 10-14 14:46 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 14:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 15:00 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-14 14:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 15:00 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 15:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T15:00:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7397f8a","commit":"77006d5","head_moved":"2026-10-14T14:46:30+00:00","last_fetch":"2026-10-14T15:00:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":34,"service":"analyzer","state":"running","uptime_s":4304},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":330132},{"commit":null,"cpu_pct":4.06,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.1,"restarts":0,"service":"db","state":"running","uptime_s":244119},{"commit":null,"cpu_pct":12.76,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":398.8,"restarts":7,"service":"harvester","state":"running","uptime_s":2144},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":28,"service":"lab-api","state":"running","uptime_s":4538},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":99.5,"restarts":34,"service":"lab-sync","state":"running","uptime_s":4578},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1647.6,"restarts":35,"service":"research","state":"running","uptime_s":4522},{"commit":"a21d6984b525","cpu_pct":51.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.9,"restarts":0,"service":"trader","state":"running","uptime_s":42701}],"cron":{"lab_ops":{"at":"2026-10-14T14:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T15:00:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-14T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T15:00:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T15:00:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
