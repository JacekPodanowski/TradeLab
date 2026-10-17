# VPS · 2026-10-17 08:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 8m · restarts 6 · CPU 0.0% · mem 73 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 13h · restarts 0 · CPU 9.7% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 13h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 4m · restarts 4 · CPU 2.2% · mem 398 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 2h 11m · restarts 6 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 11m · restarts 6 · CPU 33.7% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 2h 9m · restarts 6 · CPU 109.1% · mem 3379 MiB of 4608 MiB (73%)
- **trader** running (healthy) · up 20h 55m · restarts 0 · CPU 5.5% · mem 204 MiB of 256 MiB (80%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.8 of 95.8 GB used

## Checkout
- main @ 4d891a2 (code eae3e96) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-17 08:34 UTC (-1m ago) · HEAD last moved 10-17 08:28 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 08:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 08:30 UTC (3m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-17 08:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 08:33 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 277 task(s), about 0.1 h · status 10-17 08:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T08:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"eae3e96","commit":"4d891a2","head_moved":"2026-10-17T08:28:48+00:00","last_fetch":"2026-10-17T08:34:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.8,"restarts":6,"service":"analyzer","state":"running","uptime_s":7692},{"commit":null,"cpu_pct":9.7,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":566172},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.0,"restarts":0,"service":"db","state":"running","uptime_s":480158},{"commit":null,"cpu_pct":2.16,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":397.9,"restarts":4,"service":"harvester","state":"running","uptime_s":296},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.7,"restarts":6,"service":"lab-api","state":"running","uptime_s":7863},{"commit":null,"cpu_pct":33.66,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":7865},{"commit":null,"cpu_pct":109.13,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":3379.2,"restarts":6,"service":"research","state":"running","uptime_s":7792},{"commit":"a21d6984b525","cpu_pct":5.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":204.1,"restarts":0,"service":"trader","state":"running","uptime_s":75316}],"cron":{"lab_ops":{"at":"2026-10-17T08:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T08:30:04+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-17T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":277,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T08:33:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T08:33:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
