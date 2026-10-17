# VPS · 2026-10-17 12:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 38m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 17h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 27m · restarts 6 · CPU 1.3% · mem 447 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 1h 41m · restarts 7 · CPU 0.2% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 41m · restarts 7 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 1h 40m · restarts 7 · CPU 298.6% · mem 2196 MiB of 4608 MiB (48%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 40.1% · mem 193 MiB of 256 MiB (76%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.8 of 95.8 GB used

## Checkout
- main @ 76baf47 (code 93ccc8d) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 12:58 UTC (0m ago) · HEAD last moved 10-17 12:51 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 12:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 12:55 UTC (4m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-17 12:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 12:58 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b7a4f5884e09 · Lab b7a4f5884e09 · the same

## Research
- ON (default: default on) · queue 713 task(s), about 0.4 h · status 10-17 12:59 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T12:59:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"93ccc8d","commit":"76baf47","head_moved":"2026-10-17T12:51:51+00:00","last_fetch":"2026-10-17T12:58:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":7,"service":"analyzer","state":"running","uptime_s":5894},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":582072},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.4,"restarts":0,"service":"db","state":"running","uptime_s":496059},{"commit":null,"cpu_pct":1.31,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":447.4,"restarts":6,"service":"harvester","state":"running","uptime_s":1667},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":6105},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.2,"restarts":7,"service":"lab-sync","state":"running","uptime_s":6106},{"commit":null,"cpu_pct":298.59,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2196.5,"restarts":7,"service":"research","state":"running","uptime_s":6051},{"commit":"a21d6984b525","cpu_pct":40.11,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":193.3,"restarts":0,"service":"trader","state":"running","uptime_s":91217}],"cron":{"lab_ops":{"at":"2026-10-17T12:58:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T12:55:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-17T12:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.4,"queue_tasks":713,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T12:59:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b7a4f5884e09","bundle_pending":null,"lab_bundle":"b7a4f5884e09","last_ok":"2026-10-17T12:58:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
