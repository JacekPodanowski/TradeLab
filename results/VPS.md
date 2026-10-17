# VPS · 2026-10-17 02:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 42m · restarts 5 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 7h · restarts 0 · CPU 2.4% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 57m · restarts 1 · CPU 6.0% · mem 485 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 43m · restarts 5 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 5 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 42m · restarts 5 · CPU 0.0% · mem 569 MiB of 4608 MiB (12%)
- **trader** running (healthy) · up 14h 34m · restarts 0 · CPU 0.4% · mem 180 MiB of 256 MiB (70%)

## Disk
- data/: 5.79 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.6 of 95.8 GB used

## Checkout
- main @ 0b07ce2 (code 3d1c81f) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-17 02:12 UTC (0m ago) · HEAD last moved 10-17 02:01 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 02:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 02:10 UTC (2m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-17 02:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 02:12 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 3dc35d42f6b0 · Lab 3dc35d42f6b0 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 02:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T02:13:02+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"3d1c81f","commit":"0b07ce2","head_moved":"2026-10-17T02:01:22+00:00","last_fetch":"2026-10-17T02:12:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":2531},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":543312},{"commit":null,"cpu_pct":2.35,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.6,"restarts":0,"service":"db","state":"running","uptime_s":457299},{"commit":null,"cpu_pct":6.01,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":485.4,"restarts":1,"service":"harvester","state":"running","uptime_s":7066},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":5,"service":"lab-api","state":"running","uptime_s":2597},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.2,"restarts":5,"service":"lab-sync","state":"running","uptime_s":2613},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":568.6,"restarts":5,"service":"research","state":"running","uptime_s":2559},{"commit":"a21d6984b525","cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":179.8,"restarts":0,"service":"trader","state":"running","uptime_s":52457}],"cron":{"lab_ops":{"at":"2026-10-17T02:12:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T02:10:05+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-17T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.79,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T02:12:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3dc35d42f6b0","bundle_pending":null,"lab_bundle":"3dc35d42f6b0","last_ok":"2026-10-17T02:12:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
