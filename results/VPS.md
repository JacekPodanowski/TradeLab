# VPS · 2026-10-17 14:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 28m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 19h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 19h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 16m · restarts 7 · CPU 1.8% · mem 404 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 3h 31m · restarts 7 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 31m · restarts 7 · CPU 0.1% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 3h 30m · restarts 7 · CPU 101.3% · mem 3860 MiB of 4608 MiB (84%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 0.3% · mem 194 MiB of 256 MiB (76%)

## Disk
- data/: 5.94 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.9 of 95.8 GB used

## Checkout
- main @ ba7e739 (code 93ccc8d) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-17 14:49 UTC (0m ago) · HEAD last moved 10-17 14:41 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 14:48 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-17 14:45 UTC (4m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-17 14:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 14:49 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b7a4f5884e09 · Lab b7a4f5884e09 · the same

## Research
- ON (default: default on) · queue 236 task(s), about 0.2 h · status 10-17 14:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T14:49:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"93ccc8d","commit":"ba7e739","head_moved":"2026-10-17T14:41:44+00:00","last_fetch":"2026-10-17T14:49:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":7,"service":"analyzer","state":"running","uptime_s":12493},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":588672},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":502658},{"commit":null,"cpu_pct":1.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":404.3,"restarts":7,"service":"harvester","state":"running","uptime_s":1002},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":12704},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.4,"restarts":7,"service":"lab-sync","state":"running","uptime_s":12706},{"commit":null,"cpu_pct":101.3,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3860.5,"restarts":7,"service":"research","state":"running","uptime_s":12651},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":194.3,"restarts":0,"service":"trader","state":"running","uptime_s":97816}],"cron":{"lab_ops":{"at":"2026-10-17T14:48:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-17T14:45:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-17T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.94,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":236,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T14:48:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b7a4f5884e09","bundle_pending":null,"lab_bundle":"b7a4f5884e09","last_ok":"2026-10-17T14:49:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
