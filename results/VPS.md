# VPS · 2026-10-14 19:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 131 · CPU 71.2% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 3d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 3d 0h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 47m · restarts 9 · CPU 12.3% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 5h 27m · restarts 28 · CPU 0.7% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 5h 28m · restarts 34 · CPU 0.0% · mem 101 MiB of 256 MiB (40%)
- **research** running · up 5h 27m · restarts 35 · CPU 4.0% · mem 1721 MiB of 5632 MiB (31%)
- **trader** running (healthy) · up 16h 3m · restarts 0 · CPU 0.7% · mem 104 MiB of 256 MiB (41%)

## Disk
- data/: 5.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 8888252 (code 7397f8a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 19:11 UTC (0m ago) · HEAD last moved 10-14 18:57 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 7397f8a · dashboard 7d3ab9f · lab-api 7397f8a · lab-sync 7397f8a · research 7397f8a · trader a21d698 · main's code 7397f8a

## Cron
- lab_ops: last 10-14 19:11 UTC (1m ago), exit 0, 0.9 s
- lab_watchdog: last 10-14 19:10 UTC (1m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-14 19:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 19:11 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 90cc49db700b · Lab 90cc49db700b · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-14 19:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-14T19:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7397f8a","commit":"8888252","head_moved":"2026-10-14T18:57:06+00:00","last_fetch":"2026-10-14T19:11:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7397f8a","dashboard":"7d3ab9f","lab-api":"7397f8a","lab-sync":"7397f8a","research":"7397f8a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":71.21,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.7,"restarts":131,"service":"analyzer","state":"running","uptime_s":99},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":345252},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.9,"restarts":0,"service":"db","state":"running","uptime_s":259239},{"commit":null,"cpu_pct":12.31,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.1,"restarts":9,"service":"harvester","state":"running","uptime_s":2853},{"commit":null,"cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":28,"service":"lab-api","state":"running","uptime_s":19658},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.4,"restarts":34,"service":"lab-sync","state":"running","uptime_s":19697},{"commit":null,"cpu_pct":4.04,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1721.3,"restarts":35,"service":"research","state":"running","uptime_s":19641},{"commit":"a21d6984b525","cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":104.4,"restarts":0,"service":"trader","state":"running","uptime_s":57820}],"cron":{"lab_ops":{"at":"2026-10-14T19:11:02+00:00","exit":0,"seconds":0.9},"lab_watchdog":{"at":"2026-10-14T19:10:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-14T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T19:11:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"90cc49db700b","bundle_pending":null,"lab_bundle":"90cc49db700b","last_ok":"2026-10-14T19:11:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
