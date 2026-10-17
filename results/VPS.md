# VPS · 2026-10-17 19:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 6m · restarts 0 · CPU 0.0% · mem 72 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 7d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 6d 0h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 57m · restarts 10 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 4h 6m · restarts 0 · CPU 44.9% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 6m · restarts 0 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 4h 6m · restarts 0 · CPU 0.6% · mem 500 MiB of 4608 MiB (11%)
- **trader** running (healthy) · up 4h 6m · restarts 0 · CPU 13.6% · mem 190 MiB of 256 MiB (74%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ 9800754 (code 93ccc8d) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-17 19:33 UTC (0m ago) · HEAD last moved 10-17 19:23 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 19:33 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-17 19:30 UTC (4m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-17 19:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 19:33 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 19:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T19:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"93ccc8d","commit":"9800754","head_moved":"2026-10-17T19:23:05+00:00","last_fetch":"2026-10-17T19:33:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.2,"restarts":0,"service":"analyzer","state":"running","uptime_s":14779},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":605772},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.4,"restarts":0,"service":"db","state":"running","uptime_s":519759},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":10,"service":"harvester","state":"running","uptime_s":3434},{"commit":null,"cpu_pct":44.86,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":14779},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.7,"restarts":0,"service":"lab-sync","state":"running","uptime_s":14779},{"commit":null,"cpu_pct":0.63,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":499.7,"restarts":0,"service":"research","state":"running","uptime_s":14779},{"commit":"a21d6984b525","cpu_pct":13.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":189.8,"restarts":0,"service":"trader","state":"running","uptime_s":14779}],"cron":{"lab_ops":{"at":"2026-10-17T19:33:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-17T19:30:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-17T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T19:33:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T19:33:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
