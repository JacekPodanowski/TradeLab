# VPS · 2026-10-17 13:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 33m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 18h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 18h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 22m · restarts 6 · CPU 1.7% · mem 425 MiB of 1024 MiB (42%)
- **lab-api** running (healthy) · up 2h 36m · restarts 7 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 36m · restarts 7 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 2h 35m · restarts 7 · CPU 102.2% · mem 3239 MiB of 4608 MiB (70%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 2.5% · mem 196 MiB of 256 MiB (76%)

## Disk
- data/: 5.9 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.8 of 95.8 GB used

## Checkout
- main @ 8d8ec37 (code 93ccc8d) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 13:53 UTC (0m ago) · HEAD last moved 10-17 13:38 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 13:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 13:50 UTC (4m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-17 13:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 13:53 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b7a4f5884e09 · Lab b7a4f5884e09 · the same

## Research
- ON (default: default on) · queue 542 task(s), about 0.3 h · status 10-17 13:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T13:54:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"93ccc8d","commit":"8d8ec37","head_moved":"2026-10-17T13:38:57+00:00","last_fetch":"2026-10-17T13:53:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":7,"service":"analyzer","state":"running","uptime_s":9194},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":585372},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.3,"restarts":0,"service":"db","state":"running","uptime_s":499359},{"commit":null,"cpu_pct":1.71,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":425.2,"restarts":6,"service":"harvester","state":"running","uptime_s":4967},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":9405},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.6,"restarts":7,"service":"lab-sync","state":"running","uptime_s":9407},{"commit":null,"cpu_pct":102.18,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3238.9,"restarts":7,"service":"research","state":"running","uptime_s":9351},{"commit":"a21d6984b525","cpu_pct":2.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":195.7,"restarts":0,"service":"trader","state":"running","uptime_s":94517}],"cron":{"lab_ops":{"at":"2026-10-17T13:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T13:50:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-17T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.9,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.3,"queue_tasks":542,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T13:54:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b7a4f5884e09","bundle_pending":null,"lab_bundle":"b7a4f5884e09","last_ok":"2026-10-17T13:53:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
