# VPS · 2026-10-14 18:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 117 · CPU 38.8% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 3d 23h · restarts 0 · CPU 3.8% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 2d 23h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 14m · restarts 9 · CPU 4.8% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 4h 54m · restarts 28 · CPU 0.9% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 55m · restarts 34 · CPU 0.1% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 4h 54m · restarts 35 · CPU 0.1% · mem 1712 MiB of 5632 MiB (30%)
- **trader** running (healthy) · up 15h 30m · restarts 0 · CPU 1.5% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 0f051a0 (code 7397f8a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 18:38 UTC (0m ago) · HEAD last moved 10-14 18:25 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 18:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 18:35 UTC (4m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-14 18:07 UTC (31m ago), exit 0, 4.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 18:38 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 18:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T18:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7397f8a","commit":"0f051a0","head_moved":"2026-10-14T18:25:42+00:00","last_fetch":"2026-10-14T18:38:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":38.76,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.8,"restarts":117,"service":"analyzer","state":"running","uptime_s":29},{"commit":null,"cpu_pct":3.77,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":343271},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.9,"restarts":0,"service":"db","state":"running","uptime_s":257258},{"commit":null,"cpu_pct":4.8,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":387.2,"restarts":9,"service":"harvester","state":"running","uptime_s":873},{"commit":null,"cpu_pct":0.88,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":28,"service":"lab-api","state":"running","uptime_s":17677},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.4,"restarts":34,"service":"lab-sync","state":"running","uptime_s":17717},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1712.1,"restarts":35,"service":"research","state":"running","uptime_s":17661},{"commit":"a21d6984b525","cpu_pct":1.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.4,"restarts":0,"service":"trader","state":"running","uptime_s":55840}],"cron":{"lab_ops":{"at":"2026-10-14T18:38:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T18:35:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-14T18:07:06+00:00","exit":0,"seconds":4.6}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T18:38:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T18:38:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
