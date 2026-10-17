# VPS · 2026-10-17 08:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 46m · restarts 6 · CPU 0.0% · mem 73 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 12h · restarts 0 · CPU 4.5% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 13h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 44m · restarts 3 · CPU 1.9% · mem 399 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 1h 49m · restarts 6 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 49m · restarts 6 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 1h 47m · restarts 6 · CPU 319.9% · mem 3073 MiB of 4608 MiB (67%)
- **trader** running (healthy) · up 20h 33m · restarts 0 · CPU 0.2% · mem 203 MiB of 256 MiB (79%)

## Disk
- data/: 5.89 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.8 of 95.8 GB used

## Checkout
- main @ 3b494dc (code eae3e96) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 08:11 UTC (0m ago) · HEAD last moved 10-17 07:57 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 08:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 08:10 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-17 08:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 08:11 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 328 task(s), about 0.2 h · status 10-17 08:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T08:12:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"eae3e96","commit":"3b494dc","head_moved":"2026-10-17T07:57:12+00:00","last_fetch":"2026-10-17T08:11:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.9,"restarts":6,"service":"analyzer","state":"running","uptime_s":6374},{"commit":null,"cpu_pct":4.46,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":564853},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":478840},{"commit":null,"cpu_pct":1.88,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":398.6,"restarts":3,"service":"harvester","state":"running","uptime_s":6241},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":6,"service":"lab-api","state":"running","uptime_s":6545},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":99.5,"restarts":6,"service":"lab-sync","state":"running","uptime_s":6547},{"commit":null,"cpu_pct":319.92,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3073.0,"restarts":6,"service":"research","state":"running","uptime_s":6474},{"commit":"a21d6984b525","cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":202.7,"restarts":0,"service":"trader","state":"running","uptime_s":73998}],"cron":{"lab_ops":{"at":"2026-10-17T08:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T08:10:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-17T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.89,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":328,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T08:12:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T08:11:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
