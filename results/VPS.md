# VPS · 2026-10-17 14:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 17m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 19h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 19h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 5m · restarts 7 · CPU 16.1% · mem 404 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 3h 20m · restarts 7 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 20m · restarts 7 · CPU 0.0% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 3h 19m · restarts 7 · CPU 106.7% · mem 2971 MiB of 4608 MiB (64%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 1.0% · mem 194 MiB of 256 MiB (76%)

## Disk
- data/: 5.94 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.8 of 95.8 GB used

## Checkout
- main @ 9ef8444 (code 93ccc8d) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 14:37 UTC (0m ago) · HEAD last moved 10-17 14:26 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 14:37 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-17 14:35 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-17 14:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 14:37 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b7a4f5884e09 · Lab b7a4f5884e09 · the same

## Research
- ON (default: default on) · queue 312 task(s), about 0.2 h · status 10-17 14:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T14:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"93ccc8d","commit":"9ef8444","head_moved":"2026-10-17T14:26:03+00:00","last_fetch":"2026-10-17T14:37:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":7,"service":"analyzer","state":"running","uptime_s":11834},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":588013},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":501999},{"commit":null,"cpu_pct":16.05,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":404.1,"restarts":7,"service":"harvester","state":"running","uptime_s":343},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":12045},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.2,"restarts":7,"service":"lab-sync","state":"running","uptime_s":12047},{"commit":null,"cpu_pct":106.7,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2970.6,"restarts":7,"service":"research","state":"running","uptime_s":11992},{"commit":"a21d6984b525","cpu_pct":0.97,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":194.3,"restarts":0,"service":"trader","state":"running","uptime_s":97157}],"cron":{"lab_ops":{"at":"2026-10-17T14:37:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-17T14:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-17T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.94,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":312,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T14:37:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b7a4f5884e09","bundle_pending":null,"lab_bundle":"b7a4f5884e09","last_ok":"2026-10-17T14:37:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
