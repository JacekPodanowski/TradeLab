# VPS · 2026-10-14 20:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 157 · CPU 89.0% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 3d 0h · restarts 0 · CPU 16.4% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 42m · restarts 9 · CPU 23.8% · mem 422 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 6h 22m · restarts 28 · CPU 0.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 6h 23m · restarts 34 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 6h 22m · restarts 35 · CPU 0.5% · mem 1733 MiB of 5632 MiB (31%)
- **trader** running (healthy) · up 16h 58m · restarts 0 · CPU 3.8% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ c75a9b5 (code 7397f8a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 20:06 UTC (0m ago) · HEAD last moved 10-14 19:59 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 20:06 UTC (0m ago), exit 0, 2.7 s
- lab_watchdog: last 10-14 20:05 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-14 20:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 20:06 UTC (1m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 20:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T20:07:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7397f8a","commit":"c75a9b5","head_moved":"2026-10-14T19:59:46+00:00","last_fetch":"2026-10-14T20:06:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":88.99,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":768.0,"restarts":157,"service":"analyzer","state":"running","uptime_s":105},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":348551},{"commit":null,"cpu_pct":16.41,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":28.2,"restarts":0,"service":"db","state":"running","uptime_s":262537},{"commit":null,"cpu_pct":23.77,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":422.5,"restarts":9,"service":"harvester","state":"running","uptime_s":6152},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":28,"service":"lab-api","state":"running","uptime_s":22956},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.6,"restarts":34,"service":"lab-sync","state":"running","uptime_s":22996},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1732.6,"restarts":35,"service":"research","state":"running","uptime_s":22940},{"commit":"a21d6984b525","cpu_pct":3.81,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.4,"restarts":0,"service":"trader","state":"running","uptime_s":61119}],"cron":{"lab_ops":{"at":"2026-10-14T20:06:04+00:00","exit":0,"seconds":2.7},"lab_watchdog":{"at":"2026-10-14T20:05:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-14T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T20:06:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T20:06:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
