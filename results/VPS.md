# VPS · 2026-10-17 09:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 3m · restarts 6 · CPU 0.0% · mem 73 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 14h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 59m · restarts 4 · CPU 11.5% · mem 388 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 6m · restarts 6 · CPU 0.4% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 3h 6m · restarts 6 · CPU 0.0% · mem 106 MiB of 256 MiB (42%)
- **research** running · up 3h 4m · restarts 6 · CPU 200.1% · mem 3033 MiB of 4608 MiB (66%)
- **trader** running (healthy) · up 21h 50m · restarts 0 · CPU 0.2% · mem 200 MiB of 256 MiB (78%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.8 of 95.8 GB used

## Checkout
- main @ 3912424 (code eae3e96) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-17 09:28 UTC (0m ago) · HEAD last moved 10-17 09:16 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 09:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 09:25 UTC (3m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-17 09:07 UTC (21m ago), exit 0, 3.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 09:28 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 102 task(s), about 0.0 h · status 10-17 09:29 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T09:29:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"eae3e96","commit":"3912424","head_moved":"2026-10-17T09:16:03+00:00","last_fetch":"2026-10-17T09:28:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.8,"restarts":6,"service":"analyzer","state":"running","uptime_s":10993},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":569472},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.0,"restarts":0,"service":"db","state":"running","uptime_s":483459},{"commit":null,"cpu_pct":11.51,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":388.4,"restarts":4,"service":"harvester","state":"running","uptime_s":3596},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":6,"service":"lab-api","state":"running","uptime_s":11164},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":11166},{"commit":null,"cpu_pct":200.1,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3033.1,"restarts":6,"service":"research","state":"running","uptime_s":11093},{"commit":"a21d6984b525","cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":199.7,"restarts":0,"service":"trader","state":"running","uptime_s":78617}],"cron":{"lab_ops":{"at":"2026-10-17T09:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T09:25:04+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-17T09:07:05+00:00","exit":0,"seconds":3.6}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":102,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T09:29:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T09:28:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
