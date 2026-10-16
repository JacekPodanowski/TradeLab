# VPS · 2026-10-16 06:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 11m · restarts 9 · CPU 0.0% · mem 378 MiB of 1536 MiB (25%)
- **autoheal** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 47m · restarts 2 · CPU 8.0% · mem 374 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 5h 11m · restarts 9 · CPU 0.5% · mem 58 MiB of 256 MiB (23%)
- **lab-sync** running · up 5h 11m · restarts 9 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 5h 9m · restarts 9 · CPU 0.0% · mem 526 MiB of 5632 MiB (9%)
- **trader** running (healthy) · up 19h 9m · restarts 0 · CPU 0.3% · mem 86 MiB of 256 MiB (34%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ f1cd8c8 (code 06bbd01) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 06:27 UTC (0m ago) · HEAD last moved 10-16 06:16 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 06:27 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-16 06:25 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-16 06:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 06:27 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader c49a63923721 · Lab c49a63923721 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 06:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T06:28:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"06bbd01","commit":"f1cd8c8","head_moved":"2026-10-16T06:16:14+00:00","last_fetch":"2026-10-16T06:27:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":378.1,"restarts":9,"service":"analyzer","state":"running","uptime_s":18679},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":472213},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.3,"restarts":0,"service":"db","state":"running","uptime_s":386199},{"commit":null,"cpu_pct":7.98,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":374.0,"restarts":2,"service":"harvester","state":"running","uptime_s":6437},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.2,"restarts":9,"service":"lab-api","state":"running","uptime_s":18682},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.1,"restarts":9,"service":"lab-sync","state":"running","uptime_s":18683},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":526.2,"restarts":9,"service":"research","state":"running","uptime_s":18595},{"commit":"a21d6984b525","cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":86.4,"restarts":0,"service":"trader","state":"running","uptime_s":68994}],"cron":{"lab_ops":{"at":"2026-10-16T06:27:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-16T06:25:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-16T06:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T06:27:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c49a63923721","bundle_pending":null,"lab_bundle":"c49a63923721","last_ok":"2026-10-16T06:27:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
