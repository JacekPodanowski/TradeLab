# VPS · 2026-10-14 17:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 75 · CPU 33.4% · mem 767 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 3d 21h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 22h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 47m · restarts 8 · CPU 9.9% · mem 385 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 27m · restarts 28 · CPU 2.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 28m · restarts 34 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 3h 27m · restarts 35 · CPU 0.1% · mem 1692 MiB of 5632 MiB (30%)
- **trader** running (healthy) · up 14h 3m · restarts 0 · CPU 4.5% · mem 106 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 173a1ca (code 7397f8a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-14 17:11 UTC (0m ago) · HEAD last moved 10-14 17:07 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 17:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 17:10 UTC (2m ago), exit 0, 0.5 s
- trader_autodeploy: last 10-14 17:07 UTC (4m ago), exit 0, 4.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 17:11 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 17:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T17:12:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7397f8a","commit":"173a1ca","head_moved":"2026-10-14T17:07:26+00:00","last_fetch":"2026-10-14T17:11:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":33.37,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.4,"restarts":75,"service":"analyzer","state":"running","uptime_s":52},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":338054},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.8,"restarts":0,"service":"db","state":"running","uptime_s":252040},{"commit":null,"cpu_pct":9.86,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.1,"restarts":8,"service":"harvester","state":"running","uptime_s":2860},{"commit":null,"cpu_pct":2.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":28,"service":"lab-api","state":"running","uptime_s":12459},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.5,"restarts":34,"service":"lab-sync","state":"running","uptime_s":12499},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1691.6,"restarts":35,"service":"research","state":"running","uptime_s":12443},{"commit":"a21d6984b525","cpu_pct":4.55,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":106.0,"restarts":0,"service":"trader","state":"running","uptime_s":50622}],"cron":{"lab_ops":{"at":"2026-10-14T17:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T17:10:01+00:00","exit":0,"seconds":0.5},"trader_autodeploy":{"at":"2026-10-14T17:07:06+00:00","exit":0,"seconds":4.8}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T17:11:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T17:11:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
