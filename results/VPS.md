# VPS · 2026-10-11 20:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 42m · restarts 13 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1h 26m · restarts 0 · CPU 0.8% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 11h 22m · restarts 0 · CPU 0.0% · mem 152 MiB of 1024 MiB (15%)
- **lab-api** running (healthy) · up 43m · restarts 7 · CPU 0.2% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 13 · CPU 0.0% · mem 81 MiB of 256 MiB (32%)
- **research** running · up 42m · restarts 13 · CPU 0.1% · mem 828 MiB of 5632 MiB (15%)
- **trader** running (healthy) · up 2h 29m · restarts 0 · CPU 0.6% · mem 68 MiB of 256 MiB (26%)

## Disk
- data/: 3.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.6 of 95.8 GB used

## Checkout
- main @ 9025aa1 (code 7367f5f) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-11 20:37 UTC (0m ago) · HEAD last moved 10-11 20:25 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 7367f5f · dashboard 7d3ab9f · lab-api 7367f5f · lab-sync 7367f5f · research 7367f5f · trader b62f120 · main's code 7367f5f

## Cron
- lab_ops: last 10-11 20:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 20:35 UTC (2m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-11 20:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 20:37 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 20b45179ae4a · Lab 20b45179ae4a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 20:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T20:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"7367f5f","commit":"9025aa1","head_moved":"2026-10-11T20:25:15+00:00","last_fetch":"2026-10-11T20:37:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7367f5f","dashboard":"7d3ab9f","lab-api":"7367f5f","lab-sync":"7367f5f","research":"7367f5f","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":2539},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":91212},{"commit":null,"cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.3,"restarts":0,"service":"db","state":"running","uptime_s":5199},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":151.7,"restarts":0,"service":"harvester","state":"running","uptime_s":40941},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":2595},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":80.9,"restarts":13,"service":"lab-sync","state":"running","uptime_s":2626},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":827.5,"restarts":13,"service":"research","state":"running","uptime_s":2577},{"commit":"b62f12030ea2","cpu_pct":0.55,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":0,"service":"trader","state":"running","uptime_s":8998}],"cron":{"lab_ops":{"at":"2026-10-11T20:37:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T20:35:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-11T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.6},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T20:38:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"20b45179ae4a","bundle_pending":null,"lab_bundle":"20b45179ae4a","last_ok":"2026-10-11T20:37:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
