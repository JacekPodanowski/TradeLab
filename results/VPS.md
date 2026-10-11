# VPS · 2026-10-11 19:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 46m · restarts 10 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 0h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 10m · restarts 0 · CPU 1.1% · mem 17 MiB of 320 MiB (5%)
- **harvester** running · up 10h 6m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 46m · restarts 4 · CPU 15.5% · mem 94 MiB of 256 MiB (37%)
- **lab-sync** running · up 1h 47m · restarts 10 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 1h 46m · restarts 10 · CPU 0.0% · mem 128 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 1h 13m · restarts 0 · CPU 0.6% · mem 61 MiB of 256 MiB (24%)

## Disk
- data/: 3.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.2 of 95.8 GB used

## Checkout
- main @ 8adb627 (code 40e8acf) · behind main 2 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-11 19:21 UTC (0m ago) · HEAD last moved 10-11 19:18 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 40e8acf · dashboard 7d3ab9f · lab-api 40e8acf · lab-sync 40e8acf · research 40e8acf · trader b62f120 · main's code 40e8acf

## Cron
- lab_ops: last 10-11 19:20 UTC (2m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 19:20 UTC (1m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-11 19:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 19:21 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader db65346d838a · Lab db65346d838a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 19:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-11T19:22:02+00:00","checkout":{"behind":2,"branch":"main","changed":2,"code_commit":"40e8acf","commit":"8adb627","head_moved":"2026-10-11T19:18:16+00:00","last_fetch":"2026-10-11T19:21:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"40e8acf","dashboard":"7d3ab9f","lab-api":"40e8acf","lab-sync":"40e8acf","research":"40e8acf","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":6374},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":86652},{"commit":null,"cpu_pct":1.14,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.4,"restarts":0,"service":"db","state":"running","uptime_s":639},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":36380},{"commit":null,"cpu_pct":15.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.2,"restarts":4,"service":"lab-api","state":"running","uptime_s":6392},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":81.9,"restarts":10,"service":"lab-sync","state":"running","uptime_s":6424},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":127.5,"restarts":10,"service":"research","state":"running","uptime_s":6368},{"commit":"b62f12030ea2","cpu_pct":0.55,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":60.7,"restarts":0,"service":"trader","state":"running","uptime_s":4438}],"cron":{"lab_ops":{"at":"2026-10-11T19:20:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T19:20:05+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-11T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T19:21:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"db65346d838a","bundle_pending":null,"lab_bundle":"db65346d838a","last_ok":"2026-10-11T19:21:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
