# VPS · 2026-10-14 15:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 55m · restarts 34 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 20h · restarts 0 · CPU 5.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 20h · restarts 0 · CPU 12.2% · mem 27 MiB of 320 MiB (9%)
- **harvester** running · up 1h 19m · restarts 7 · CPU 9.2% · mem 419 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 1h 59m · restarts 28 · CPU 0.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 0m · restarts 34 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 1h 59m · restarts 35 · CPU 0.1% · mem 1668 MiB of 5632 MiB (30%)
- **trader** running (healthy) · up 12h 35m · restarts 0 · CPU 2.1% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 23266e6 (code 7397f8a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 15:43 UTC (0m ago) · HEAD last moved 10-14 15:33 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 15:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 15:40 UTC (4m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-14 15:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 15:43 UTC (0m ago)) · broker not connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 15:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T15:44:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7397f8a","commit":"23266e6","head_moved":"2026-10-14T15:33:26+00:00","last_fetch":"2026-10-14T15:43:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":34,"service":"analyzer","state":"running","uptime_s":6945},{"commit":null,"cpu_pct":4.95,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":332773},{"commit":null,"cpu_pct":12.17,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.4,"restarts":0,"service":"db","state":"running","uptime_s":246760},{"commit":null,"cpu_pct":9.18,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":418.9,"restarts":7,"service":"harvester","state":"running","uptime_s":4784},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":28,"service":"lab-api","state":"running","uptime_s":7179},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.7,"restarts":34,"service":"lab-sync","state":"running","uptime_s":7218},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1668.1,"restarts":35,"service":"research","state":"running","uptime_s":7162},{"commit":"a21d6984b525","cpu_pct":2.09,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.1,"restarts":0,"service":"trader","state":"running","uptime_s":45341}],"cron":{"lab_ops":{"at":"2026-10-14T15:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T15:40:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-14T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T15:43:43+00:00"},"trader":{"broker_connected":false,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T15:43:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
