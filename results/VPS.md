# VPS · 2026-10-14 21:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 183 · CPU 52.5% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 1h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 1h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 36m · restarts 10 · CPU 14.6% · mem 441 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 7h 16m · restarts 28 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 17m · restarts 34 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 7h 16m · restarts 35 · CPU 0.1% · mem 1743 MiB of 5632 MiB (31%)
- **trader** running (healthy) · up 17h 52m · restarts 0 · CPU 0.8% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 8dc7b0f (code 7397f8a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 21:00 UTC (0m ago) · HEAD last moved 10-14 20:46 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 21:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 21:00 UTC (0m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-14 20:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 21:00 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 21:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T21:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7397f8a","commit":"8dc7b0f","head_moved":"2026-10-14T20:46:51+00:00","last_fetch":"2026-10-14T21:00:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":52.46,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.9,"restarts":183,"service":"analyzer","state":"running","uptime_s":110},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":351792},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.0,"restarts":0,"service":"db","state":"running","uptime_s":265779},{"commit":null,"cpu_pct":14.55,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":441.4,"restarts":10,"service":"harvester","state":"running","uptime_s":2187},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":28,"service":"lab-api","state":"running","uptime_s":26198},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.5,"restarts":34,"service":"lab-sync","state":"running","uptime_s":26238},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1742.8,"restarts":35,"service":"research","state":"running","uptime_s":26182},{"commit":"a21d6984b525","cpu_pct":0.76,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.4,"restarts":0,"service":"trader","state":"running","uptime_s":64361}],"cron":{"lab_ops":{"at":"2026-10-14T21:00:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T21:00:05+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-14T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T21:00:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T21:00:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
