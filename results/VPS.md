# VPS · 2026-10-17 02:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 53m · restarts 5 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 7h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 7h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 2h 8m · restarts 1 · CPU 97.9% · mem 488 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 54m · restarts 5 · CPU 2.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 5 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 53m · restarts 5 · CPU 110.6% · mem 1353 MiB of 4608 MiB (29%)
- **trader** running (healthy) · up 14h 45m · restarts 0 · CPU 1.4% · mem 180 MiB of 256 MiB (70%)

## Disk
- data/: 5.79 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.6 of 95.8 GB used

## Checkout
- main @ 7c23507 (code 3d1c81f) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 02:23 UTC (0m ago) · HEAD last moved 10-17 02:17 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 02:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 02:20 UTC (3m ago), exit 0, 5.5 s
- trader_autodeploy: last 10-17 02:07 UTC (17m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 02:23 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 3dc35d42f6b0 · Lab 3dc35d42f6b0 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 02:23 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T02:24:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"3d1c81f","commit":"7c23507","head_moved":"2026-10-17T02:17:20+00:00","last_fetch":"2026-10-17T02:23:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":3192},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":543973},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":457960},{"commit":null,"cpu_pct":97.9,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":487.5,"restarts":1,"service":"harvester","state":"running","uptime_s":7727},{"commit":null,"cpu_pct":2.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":3257},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.0,"restarts":5,"service":"lab-sync","state":"running","uptime_s":3274},{"commit":null,"cpu_pct":110.6,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1352.7,"restarts":5,"service":"research","state":"running","uptime_s":3219},{"commit":"a21d6984b525","cpu_pct":1.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":179.8,"restarts":0,"service":"trader","state":"running","uptime_s":53118}],"cron":{"lab_ops":{"at":"2026-10-17T02:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T02:20:06+00:00","exit":0,"seconds":5.5},"trader_autodeploy":{"at":"2026-10-17T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.79,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T02:23:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3dc35d42f6b0","bundle_pending":null,"lab_bundle":"3dc35d42f6b0","last_ok":"2026-10-17T02:23:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
