# VPS · 2026-10-14 16:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 54 · CPU 90.7% · mem 234 MiB of 768 MiB (30%)
- **autoheal** running (healthy) · up 3d 21h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 21h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 3m · restarts 8 · CPU 9.9% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 2h 43m · restarts 28 · CPU 1.0% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 44m · restarts 34 · CPU 0.0% · mem 101 MiB of 256 MiB (39%)
- **research** running · up 2h 43m · restarts 35 · CPU 0.4% · mem 1680 MiB of 5632 MiB (30%)
- **trader** running (healthy) · up 13h 19m · restarts 0 · CPU 0.3% · mem 106 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ c461dc7 (code 7397f8a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 16:27 UTC (0m ago) · HEAD last moved 10-14 16:20 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 16:27 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 16:25 UTC (2m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-14 16:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 16:27 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 16:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T16:28:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7397f8a","commit":"c461dc7","head_moved":"2026-10-14T16:20:28+00:00","last_fetch":"2026-10-14T16:27:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":90.73,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":233.7,"restarts":54,"service":"analyzer","state":"running","uptime_s":9},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":335413},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.8,"restarts":0,"service":"db","state":"running","uptime_s":249400},{"commit":null,"cpu_pct":9.88,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.2,"restarts":8,"service":"harvester","state":"running","uptime_s":220},{"commit":null,"cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":28,"service":"lab-api","state":"running","uptime_s":9819},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.6,"restarts":34,"service":"lab-sync","state":"running","uptime_s":9858},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1680.4,"restarts":35,"service":"research","state":"running","uptime_s":9803},{"commit":"a21d6984b525","cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":105.9,"restarts":0,"service":"trader","state":"running","uptime_s":47982}],"cron":{"lab_ops":{"at":"2026-10-14T16:27:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T16:25:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-14T16:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T16:27:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T16:27:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
