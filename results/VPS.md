# VPS · 2026-10-14 18:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 102 · CPU 54.2% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 3d 22h · restarts 0 · CPU 1.7% · mem 9 MiB of 64 MiB (14%)
- **db** running (healthy) · up 2d 22h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 42m · restarts 8 · CPU 10.0% · mem 409 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 4h 22m · restarts 28 · CPU 0.5% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 23m · restarts 34 · CPU 76.8% · mem 119 MiB of 256 MiB (46%)
- **research** running · up 4h 22m · restarts 35 · CPU 0.3% · mem 1709 MiB of 5632 MiB (30%)
- **trader** running (healthy) · up 14h 58m · restarts 0 · CPU 0.6% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ ceea87d (code 7397f8a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 18:07 UTC (0m ago) · HEAD last moved 10-14 17:54 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 18:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 18:05 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-14 17:07 UTC (59m ago), exit 0, 4.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 18:06 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 18:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T18:07:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7397f8a","commit":"ceea87d","head_moved":"2026-10-14T17:54:20+00:00","last_fetch":"2026-10-14T18:07:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":54.2,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.9,"restarts":102,"service":"analyzer","state":"running","uptime_s":101},{"commit":null,"cpu_pct":1.66,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":341352},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.1,"restarts":0,"service":"db","state":"running","uptime_s":255339},{"commit":null,"cpu_pct":9.99,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":409.0,"restarts":8,"service":"harvester","state":"running","uptime_s":6159},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":28,"service":"lab-api","state":"running","uptime_s":15758},{"commit":null,"cpu_pct":76.84,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.6,"restarts":34,"service":"lab-sync","state":"running","uptime_s":15797},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1709.1,"restarts":35,"service":"research","state":"running","uptime_s":15742},{"commit":"a21d6984b525","cpu_pct":0.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.4,"restarts":0,"service":"trader","state":"running","uptime_s":53921}],"cron":{"lab_ops":{"at":"2026-10-14T18:06:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T18:05:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-14T17:07:06+00:00","exit":0,"seconds":4.8}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T18:06:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T18:06:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
