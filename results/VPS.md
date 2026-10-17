# VPS · 2026-10-17 15:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 1m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 20h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 20h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 49m · restarts 7 · CPU 5.6% · mem 378 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 4h 4m · restarts 7 · CPU 0.9% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 4m · restarts 7 · CPU 0.0% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 4h 3m · restarts 7 · CPU 117.4% · mem 3257 MiB of 4608 MiB (71%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 60.3% · mem 203 MiB of 256 MiB (79%)

## Disk
- data/: 6.03 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ 06603dd (code 93ccc8d) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-17 15:21 UTC (0m ago) · HEAD last moved 10-17 15:13 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 15:21 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 15:20 UTC (1m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-17 15:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 15:21 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b7a4f5884e09 · Lab b7a4f5884e09 · the same

## Research
- ON (default: default on) · queue 96 task(s), about 0.1 h · status 10-17 15:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T15:22:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"93ccc8d","commit":"06603dd","head_moved":"2026-10-17T15:13:06+00:00","last_fetch":"2026-10-17T15:21:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":7,"service":"analyzer","state":"running","uptime_s":14474},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":590652},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":504639},{"commit":null,"cpu_pct":5.58,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":377.8,"restarts":7,"service":"harvester","state":"running","uptime_s":2982},{"commit":null,"cpu_pct":0.91,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.9,"restarts":7,"service":"lab-api","state":"running","uptime_s":14685},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.5,"restarts":7,"service":"lab-sync","state":"running","uptime_s":14686},{"commit":null,"cpu_pct":117.37,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3257.3,"restarts":7,"service":"research","state":"running","uptime_s":14631},{"commit":"a21d6984b525","cpu_pct":60.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":202.7,"restarts":0,"service":"trader","state":"running","uptime_s":99797}],"cron":{"lab_ops":{"at":"2026-10-17T15:21:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T15:20:05+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-17T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.03,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":96,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T15:21:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b7a4f5884e09","bundle_pending":null,"lab_bundle":"b7a4f5884e09","last_ok":"2026-10-17T15:21:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
