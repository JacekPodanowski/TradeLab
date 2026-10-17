# VPS · 2026-10-17 15:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 27m · restarts 0 · CPU 0.0% · mem 72 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 20h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 20h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 22m · restarts 7 · CPU 3.9% · mem 382 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 27m · restarts 0 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 27m · restarts 0 · CPU 2.7% · mem 86 MiB of 256 MiB (34%)
- **research** running · up 27m · restarts 0 · CPU 245.2% · mem 3409 MiB of 4608 MiB (74%)
- **trader** running (healthy) · up 27m · restarts 0 · CPU 14.9% · mem 77 MiB of 256 MiB (30%)

## Disk
- data/: 6.06 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ e487dd5 (code 93ccc8d) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-17 15:54 UTC (0m ago) · HEAD last moved 10-17 15:43 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 15:54 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 15:55 UTC (-1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-17 15:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 15:54 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 75 task(s), about 0.0 h · status 10-17 15:55 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T15:55:01+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"93ccc8d","commit":"e487dd5","head_moved":"2026-10-17T15:43:29+00:00","last_fetch":"2026-10-17T15:54:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.2,"restarts":0,"service":"analyzer","state":"running","uptime_s":1638},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":592631},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.4,"restarts":0,"service":"db","state":"running","uptime_s":506618},{"commit":null,"cpu_pct":3.89,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":381.6,"restarts":7,"service":"harvester","state":"running","uptime_s":4962},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":0,"service":"lab-api","state":"running","uptime_s":1638},{"commit":null,"cpu_pct":2.7,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":1638},{"commit":null,"cpu_pct":245.15,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3408.9,"restarts":0,"service":"research","state":"running","uptime_s":1638},{"commit":"a21d6984b525","cpu_pct":14.89,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.2,"restarts":0,"service":"trader","state":"running","uptime_s":1638}],"cron":{"lab_ops":{"at":"2026-10-17T15:54:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T15:55:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-17T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.06,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":75,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T15:55:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T15:54:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
