# VPS · 2026-10-23 04:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 14h 12m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 12h · restarts 0 · CPU 10.3% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 14h 16m · restarts 26 · CPU 0.3% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 12h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 2h 8m · restarts 17 · CPU 6.6% · mem 451 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 14h 16m · restarts 4 · CPU 0.5% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 14h 17m · restarts 4 · CPU 0.0% · mem 124 MiB of 256 MiB (48%)
- **research** running · up 14h 16m · restarts 4 · CPU 0.0% · mem 554 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 18h 6m · restarts 0 · CPU 3.1% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ bf4040c (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 04:27 UTC (0m ago) · HEAD last moved 10-23 04:22 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 04:27 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 04:25 UTC (2m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-23 04:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 04:27 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 04:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T04:28:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"bf4040c","head_moved":"2026-10-23T04:22:28+00:00","last_fetch":"2026-10-23T04:27:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":51129},{"commit":null,"cpu_pct":10.32,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":388958},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.5,"restarts":26,"service":"dashboard","state":"running","uptime_s":51395},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.5,"restarts":0,"service":"db","state":"running","uptime_s":388958},{"commit":null,"cpu_pct":6.56,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":451.1,"restarts":17,"service":"harvester","state":"running","uptime_s":7706},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":51394},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.7,"restarts":4,"service":"lab-sync","state":"running","uptime_s":51426},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":554.5,"restarts":4,"service":"research","state":"running","uptime_s":51386},{"commit":"efc9857b8379","cpu_pct":3.1,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.3,"restarts":0,"service":"trader","state":"running","uptime_s":65174}],"cron":{"lab_ops":{"at":"2026-10-23T04:27:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T04:25:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-23T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T04:27:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T04:27:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
