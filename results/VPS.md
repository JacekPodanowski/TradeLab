# VPS · 2026-10-17 17:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 55m · restarts 0 · CPU 0.0% · mem 72 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 22h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 49m · restarts 8 · CPU 1.9% · mem 377 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 1h 55m · restarts 0 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 55m · restarts 0 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 1h 55m · restarts 0 · CPU 0.1% · mem 456 MiB of 4608 MiB (10%)
- **trader** running (healthy) · up 1h 55m · restarts 0 · CPU 0.5% · mem 179 MiB of 256 MiB (70%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ ca9b0ca (code 93ccc8d) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-17 17:22 UTC (0m ago) · HEAD last moved 10-17 17:17 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 17:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 17:20 UTC (2m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-17 17:07 UTC (15m ago), exit 0, 3.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 17:22 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 17:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T17:23:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"93ccc8d","commit":"ca9b0ca","head_moved":"2026-10-17T17:17:33+00:00","last_fetch":"2026-10-17T17:22:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.2,"restarts":0,"service":"analyzer","state":"running","uptime_s":6918},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":597912},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.3,"restarts":0,"service":"db","state":"running","uptime_s":511898},{"commit":null,"cpu_pct":1.88,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":376.7,"restarts":8,"service":"harvester","state":"running","uptime_s":2979},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":6918},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":6918},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":455.5,"restarts":0,"service":"research","state":"running","uptime_s":6918},{"commit":"a21d6984b525","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":179.1,"restarts":0,"service":"trader","state":"running","uptime_s":6918}],"cron":{"lab_ops":{"at":"2026-10-17T17:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T17:20:05+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-17T17:07:04+00:00","exit":0,"seconds":3.6}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T17:22:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T17:22:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
