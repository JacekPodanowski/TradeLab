# VPS · 2026-10-17 01:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 5 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 6h · restarts 0 · CPU 3.9% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 6h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 35m · restarts 1 · CPU 97.5% · mem 539 MiB of 1024 MiB (53%)
- **lab-api** running (healthy) · up 21m · restarts 5 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 5 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 20m · restarts 5 · CPU 228.4% · mem 1551 MiB of 4608 MiB (34%)
- **trader** running (healthy) · up 14h 12m · restarts 0 · CPU 0.2% · mem 174 MiB of 256 MiB (68%)

## Disk
- data/: 5.79 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.6 of 95.8 GB used

## Checkout
- main @ 397d93c (code 3d1c81f) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-17 01:50 UTC (0m ago) · HEAD last moved 10-17 01:45 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 01:50 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-17 01:50 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-17 01:07 UTC (43m ago), exit 0, 3.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 01:50 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 6a6ff11922b7 · Lab 6a6ff11922b7 · the same

## Research
- ON (default: default on) · queue 150 task(s), about 0.1 h · status 10-17 01:51 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T01:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"3d1c81f","commit":"397d93c","head_moved":"2026-10-17T01:45:31+00:00","last_fetch":"2026-10-17T01:50:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":1212},{"commit":null,"cpu_pct":3.85,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":541992},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":455979},{"commit":null,"cpu_pct":97.53,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":539.4,"restarts":1,"service":"harvester","state":"running","uptime_s":5746},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":5,"service":"lab-api","state":"running","uptime_s":1277},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":83.8,"restarts":5,"service":"lab-sync","state":"running","uptime_s":1293},{"commit":null,"cpu_pct":228.37,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1551.4,"restarts":5,"service":"research","state":"running","uptime_s":1239},{"commit":"a21d6984b525","cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":174.1,"restarts":0,"service":"trader","state":"running","uptime_s":51137}],"cron":{"lab_ops":{"at":"2026-10-17T01:50:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-17T01:50:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-17T01:07:05+00:00","exit":0,"seconds":3.7}},"disk":{"data_gb":5.79,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":150,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T01:51:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6a6ff11922b7","bundle_pending":null,"lab_bundle":"6a6ff11922b7","last_ok":"2026-10-17T01:50:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
