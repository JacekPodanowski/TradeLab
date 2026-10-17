# VPS · 2026-10-17 06:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 36m · restarts 5 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 10h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 10h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 40m · restarts 2 · CPU 1.3% · mem 398 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 4h 37m · restarts 5 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 37m · restarts 5 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 4h 36m · restarts 5 · CPU 293.9% · mem 2725 MiB of 4608 MiB (59%)
- **trader** running (healthy) · up 18h 28m · restarts 0 · CPU 0.3% · mem 210 MiB of 256 MiB (82%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 38e13e3 (code 3d1c81f) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 06:06 UTC (0m ago) · HEAD last moved 10-17 05:56 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 06:06 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 10-17 06:05 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-17 06:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 06:06 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 451b05ff0ba5 · Lab 451b05ff0ba5 · the same

## Research
- ON (default: default on) · queue 109 task(s), about 0.0 h · status 10-17 06:07 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T06:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"3d1c81f","commit":"38e13e3","head_moved":"2026-10-17T05:56:54+00:00","last_fetch":"2026-10-17T06:06:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":5,"service":"analyzer","state":"running","uptime_s":16571},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":557351},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":471338},{"commit":null,"cpu_pct":1.34,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":397.6,"restarts":2,"service":"harvester","state":"running","uptime_s":6004},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":16636},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.8,"restarts":5,"service":"lab-sync","state":"running","uptime_s":16652},{"commit":null,"cpu_pct":293.87,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2724.9,"restarts":5,"service":"research","state":"running","uptime_s":16598},{"commit":"a21d6984b525","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":209.5,"restarts":0,"service":"trader","state":"running","uptime_s":66496}],"cron":{"lab_ops":{"at":"2026-10-17T06:06:01+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-17T06:05:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-17T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":109,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T06:07:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"451b05ff0ba5","bundle_pending":null,"lab_bundle":"451b05ff0ba5","last_ok":"2026-10-17T06:06:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
