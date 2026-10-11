# VPS · 2026-10-11 21:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 37m · restarts 13 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 2h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2h 21m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 12h 17m · restarts 0 · CPU 0.0% · mem 171 MiB of 1024 MiB (17%)
- **lab-api** running (healthy) · up 1h 38m · restarts 7 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 38m · restarts 13 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 1h 37m · restarts 13 · CPU 102.7% · mem 681 MiB of 5632 MiB (12%)
- **trader** running (healthy) · up 3h 24m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 3.51 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.7 of 95.8 GB used

## Checkout
- main @ e822576 (code 7367f5f) · behind main 1 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-11 21:32 UTC (0m ago) · HEAD last moved 10-11 21:26 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 7367f5f · dashboard 7d3ab9f · lab-api 7367f5f · lab-sync 7367f5f · research 7367f5f · trader b62f120 · main's code 7367f5f

## Cron
- lab_ops: last 10-11 21:32 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-11 21:30 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-11 21:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 21:32 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader f7b7e3d2a01f · Lab f7b7e3d2a01f · the same

## Research
- ON (default: default on) · queue 13 task(s), about 0.0 h · status 10-11 21:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T21:33:03+00:00","checkout":{"behind":1,"branch":"main","changed":8,"code_commit":"7367f5f","commit":"e822576","head_moved":"2026-10-11T21:26:47+00:00","last_fetch":"2026-10-11T21:32:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7367f5f","dashboard":"7d3ab9f","lab-api":"7367f5f","lab-sync":"7367f5f","research":"7367f5f","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":5840},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":94513},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.4,"restarts":0,"service":"db","state":"running","uptime_s":8499},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":171.1,"restarts":0,"service":"harvester","state":"running","uptime_s":44241},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":5896},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.2,"restarts":13,"service":"lab-sync","state":"running","uptime_s":5926},{"commit":null,"cpu_pct":102.71,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":680.7,"restarts":13,"service":"research","state":"running","uptime_s":5878},{"commit":"b62f12030ea2","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.3,"restarts":0,"service":"trader","state":"running","uptime_s":12299}],"cron":{"lab_ops":{"at":"2026-10-11T21:32:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-11T21:30:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-11T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.51,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.7},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":6,"next_change":null,"queue_eta_h":0.0,"queue_tasks":13,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T21:33:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f7b7e3d2a01f","bundle_pending":null,"lab_bundle":"f7b7e3d2a01f","last_ok":"2026-10-11T21:32:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
