# VPS · 2026-10-17 15:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 50m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 19h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 19h · restarts 0 · CPU 4.5% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 38m · restarts 7 · CPU 3.9% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 53m · restarts 7 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 53m · restarts 7 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 3h 52m · restarts 7 · CPU 299.6% · mem 2605 MiB of 4608 MiB (57%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 1.7% · mem 205 MiB of 256 MiB (80%)

## Disk
- data/: 5.94 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.9 of 95.8 GB used

## Checkout
- main @ b18b753 (code 93ccc8d) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 15:10 UTC (0m ago) · HEAD last moved 10-17 14:57 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 15:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 15:10 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-17 15:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 15:10 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b7a4f5884e09 · Lab b7a4f5884e09 · the same

## Research
- ON (default: default on) · queue 177 task(s), about 0.1 h · status 10-17 15:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T15:11:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"93ccc8d","commit":"b18b753","head_moved":"2026-10-17T14:57:26+00:00","last_fetch":"2026-10-17T15:10:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":7,"service":"analyzer","state":"running","uptime_s":13814},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":589992},{"commit":null,"cpu_pct":4.55,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":503979},{"commit":null,"cpu_pct":3.86,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.6,"restarts":7,"service":"harvester","state":"running","uptime_s":2323},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":14025},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.2,"restarts":7,"service":"lab-sync","state":"running","uptime_s":14026},{"commit":null,"cpu_pct":299.59,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2605.1,"restarts":7,"service":"research","state":"running","uptime_s":13971},{"commit":"a21d6984b525","cpu_pct":1.66,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":204.8,"restarts":0,"service":"trader","state":"running","uptime_s":99137}],"cron":{"lab_ops":{"at":"2026-10-17T15:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T15:10:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-17T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.94,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":177,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T15:11:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b7a4f5884e09","bundle_pending":null,"lab_bundle":"b7a4f5884e09","last_ok":"2026-10-17T15:10:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
