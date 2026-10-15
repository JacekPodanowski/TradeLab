# VPS · 2026-10-15 17:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 17m · restarts 7 · CPU 0.0% · mem 413 MiB of 1536 MiB (27%)
- **autoheal** running (healthy) · up 4d 21h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 21h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 39m · restarts 3 · CPU 30.2% · mem 410 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 3h 17m · restarts 7 · CPU 0.8% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 17m · restarts 7 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 3h 16m · restarts 7 · CPU 0.0% · mem 395 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 5h 45m · restarts 0 · CPU 0.5% · mem 97 MiB of 256 MiB (38%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ af54d18 (code 04bd815) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-15 17:03 UTC (0m ago) · HEAD last moved 10-15 16:55 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 04bd815 · dashboard 7d3ab9f · lab-api 04bd815 · lab-sync 04bd815 · research 04bd815 · trader a21d698 · main's code 04bd815

## Cron
- lab_ops: last 10-15 17:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 17:00 UTC (4m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-15 16:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 17:03 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader fafa02bb248f · Lab fafa02bb248f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 17:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T17:04:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"04bd815","commit":"af54d18","head_moved":"2026-10-15T16:55:56+00:00","last_fetch":"2026-10-15T17:03:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"04bd815","dashboard":"7d3ab9f","lab-api":"04bd815","lab-sync":"04bd815","research":"04bd815","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":413.3,"restarts":7,"service":"analyzer","state":"running","uptime_s":11836},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":423973},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":31.5,"restarts":0,"service":"db","state":"running","uptime_s":337959},{"commit":null,"cpu_pct":30.25,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":410.0,"restarts":3,"service":"harvester","state":"running","uptime_s":2340},{"commit":null,"cpu_pct":0.81,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":7,"service":"lab-api","state":"running","uptime_s":11836},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.3,"restarts":7,"service":"lab-sync","state":"running","uptime_s":11840},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":394.9,"restarts":7,"service":"research","state":"running","uptime_s":11779},{"commit":"a21d6984b525","cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":97.0,"restarts":0,"service":"trader","state":"running","uptime_s":20754}],"cron":{"lab_ops":{"at":"2026-10-15T17:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T17:00:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-15T16:07:03+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T17:03:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"fafa02bb248f","bundle_pending":null,"lab_bundle":"fafa02bb248f","last_ok":"2026-10-15T17:03:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
