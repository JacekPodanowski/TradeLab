# VPS · 2026-10-11 20:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 13 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 0h · restarts 0 · CPU 6.8% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1h 4m · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 11h 0m · restarts 0 · CPU 168.2% · mem 638 MiB of 1024 MiB (62%)
- **lab-api** running (healthy) · up 21m · restarts 7 · CPU 0.4% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 13 · CPU 0.0% · mem 61 MiB of 256 MiB (24%)
- **research** running · up 20m · restarts 13 · CPU 42.1% · mem 603 MiB of 5632 MiB (11%)
- **trader** running (healthy) · up 2h 7m · restarts 0 · CPU 1.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 3.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.6 of 95.8 GB used

## Checkout
- main @ 38c1995 (code 7367f5f) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-11 20:15 UTC (0m ago) · HEAD last moved 10-11 20:09 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 7367f5f · dashboard 7d3ab9f · lab-api 7367f5f · lab-sync 7367f5f · research 7367f5f · trader b62f120 · main's code 7367f5f

## Cron
- lab_ops: last 10-11 20:15 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-11 20:15 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-11 20:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 20:15 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 88e5381e0fa8 · Lab 88e5381e0fa8 · the same

## Research
- ON (default: default on) · queue 7 task(s), about 0.0 h · status 10-11 20:16 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T20:16:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"7367f5f","commit":"38c1995","head_moved":"2026-10-11T20:09:47+00:00","last_fetch":"2026-10-11T20:15:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7367f5f","dashboard":"7d3ab9f","lab-api":"7367f5f","lab-sync":"7367f5f","research":"7367f5f","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":1219},{"commit":null,"cpu_pct":6.76,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":89892},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.8,"restarts":0,"service":"db","state":"running","uptime_s":3878},{"commit":null,"cpu_pct":168.25,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":638.5,"restarts":0,"service":"harvester","state":"running","uptime_s":39620},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.3,"restarts":7,"service":"lab-api","state":"running","uptime_s":1274},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":61.0,"restarts":13,"service":"lab-sync","state":"running","uptime_s":1305},{"commit":null,"cpu_pct":42.14,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":602.9,"restarts":13,"service":"research","state":"running","uptime_s":1257},{"commit":"b62f12030ea2","cpu_pct":1.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":0,"service":"trader","state":"running","uptime_s":7678}],"cron":{"lab_ops":{"at":"2026-10-11T20:15:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-11T20:15:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-11T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.6},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":7,"next_change":null,"queue_eta_h":0.0,"queue_tasks":7,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T20:16:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88e5381e0fa8","bundle_pending":null,"lab_bundle":"88e5381e0fa8","last_ok":"2026-10-11T20:15:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
