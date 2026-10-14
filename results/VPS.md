# VPS · 2026-10-14 17:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 70 · CPU 42.8% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 3d 21h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 21h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 36m · restarts 8 · CPU 5.7% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 16m · restarts 28 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 17m · restarts 34 · CPU 0.0% · mem 101 MiB of 256 MiB (40%)
- **research** running · up 3h 16m · restarts 35 · CPU 0.1% · mem 1690 MiB of 5632 MiB (30%)
- **trader** running (healthy) · up 13h 52m · restarts 0 · CPU 0.8% · mem 106 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 2e9be4c (code 7397f8a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 17:00 UTC (0m ago) · HEAD last moved 10-14 16:51 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 17:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 17:00 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-14 16:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 17:00 UTC (1m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 17:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T17:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7397f8a","commit":"2e9be4c","head_moved":"2026-10-14T16:51:45+00:00","last_fetch":"2026-10-14T17:00:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":42.75,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.9,"restarts":70,"service":"analyzer","state":"running","uptime_s":24},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":337392},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.8,"restarts":0,"service":"db","state":"running","uptime_s":251379},{"commit":null,"cpu_pct":5.73,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.6,"restarts":8,"service":"harvester","state":"running","uptime_s":2199},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":28,"service":"lab-api","state":"running","uptime_s":11798},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.2,"restarts":34,"service":"lab-sync","state":"running","uptime_s":11838},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1689.6,"restarts":35,"service":"research","state":"running","uptime_s":11782},{"commit":"a21d6984b525","cpu_pct":0.81,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":106.0,"restarts":0,"service":"trader","state":"running","uptime_s":49961}],"cron":{"lab_ops":{"at":"2026-10-14T17:00:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T17:00:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-14T16:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T17:00:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T17:00:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
