# VPS · 2026-10-23 04:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 14h 1m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 11h · restarts 0 · CPU 15.7% · mem 6 MiB of 64 MiB (9%)
- **dashboard** running (healthy) · up 14h 5m · restarts 26 · CPU 0.6% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 1h 57m · restarts 17 · CPU 2.0% · mem 451 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 14h 5m · restarts 4 · CPU 0.3% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 14h 6m · restarts 4 · CPU 34.9% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 14h 5m · restarts 4 · CPU 0.0% · mem 553 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 17h 55m · restarts 0 · CPU 7.1% · mem 190 MiB of 512 MiB (37%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ c7ee6fc (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 04:16 UTC (0m ago) · HEAD last moved 10-23 04:06 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 04:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 04:15 UTC (2m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-23 04:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 04:17 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 04:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T04:17:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"c7ee6fc","head_moved":"2026-10-23T04:06:45+00:00","last_fetch":"2026-10-23T04:16:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":50471},{"commit":null,"cpu_pct":15.71,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":5.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":388300},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":50738},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.5,"restarts":0,"service":"db","state":"running","uptime_s":388300},{"commit":null,"cpu_pct":1.97,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":450.9,"restarts":17,"service":"harvester","state":"running","uptime_s":7048},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":50737},{"commit":null,"cpu_pct":34.93,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.1,"restarts":4,"service":"lab-sync","state":"running","uptime_s":50769},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":552.9,"restarts":4,"service":"research","state":"running","uptime_s":50728},{"commit":"efc9857b8379","cpu_pct":7.12,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":189.7,"restarts":0,"service":"trader","state":"running","uptime_s":64516}],"cron":{"lab_ops":{"at":"2026-10-23T04:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T04:15:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-23T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T04:16:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T04:17:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
