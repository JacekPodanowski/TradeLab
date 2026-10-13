# VPS · 2026-10-13 02:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 39m · restarts 28 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 6h · restarts 0 · CPU 4.7% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 3h 5m · restarts 5 · CPU 83.1% · mem 627 MiB of 1024 MiB (61%)
- **lab-api** running (healthy) · up 42m · restarts 22 · CPU 0.6% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 43m · restarts 28 · CPU 0.0% · mem 74 MiB of 256 MiB (29%)
- **research** running · up 42m · restarts 29 · CPU 227.6% · mem 1223 MiB of 5632 MiB (22%)
- **trader** running (healthy) · up 22h 52m · restarts 0 · CPU 0.5% · mem 74 MiB of 256 MiB (29%)

## Disk
- data/: 5.16 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 54c95e2 (code 3029cde) · behind main 0 (as of the last fetch) · 75 changed tracked file(s)
- last fetch 10-13 02:00 UTC (0m ago) · HEAD last moved 10-13 01:49 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 02:00 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-13 02:00 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-13 01:07 UTC (53m ago), exit 0, 5.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 02:00 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader c5879ebfcd0e · Lab c5879ebfcd0e · the same

## Research
- ON (default: default on) · queue 18 task(s), about 0.0 h · status 10-13 02:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T02:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":75,"code_commit":"3029cde","commit":"54c95e2","head_moved":"2026-10-13T01:49:10+00:00","last_fetch":"2026-10-13T02:00:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":2387},{"commit":null,"cpu_pct":4.69,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":196992},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.0,"restarts":0,"service":"db","state":"running","uptime_s":110978},{"commit":null,"cpu_pct":83.09,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":627.3,"restarts":5,"service":"harvester","state":"running","uptime_s":11109},{"commit":null,"cpu_pct":0.55,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.1,"restarts":22,"service":"lab-api","state":"running","uptime_s":2571},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":74.3,"restarts":28,"service":"lab-sync","state":"running","uptime_s":2596},{"commit":null,"cpu_pct":227.55,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1222.7,"restarts":29,"service":"research","state":"running","uptime_s":2554},{"commit":"1a80d4ccc6b8","cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.3,"restarts":0,"service":"trader","state":"running","uptime_s":82367}],"cron":{"lab_ops":{"at":"2026-10-13T02:00:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-13T02:00:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-13T01:07:06+00:00","exit":0,"seconds":5.4}},"disk":{"data_gb":5.16,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":18,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T02:01:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c5879ebfcd0e","bundle_pending":null,"lab_bundle":"c5879ebfcd0e","last_ok":"2026-10-13T02:00:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
