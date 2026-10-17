# VPS · 2026-10-17 02:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 26m · restarts 5 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 7h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 7h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 2h 41m · restarts 1 · CPU 60.8% · mem 504 MiB of 1024 MiB (49%)
- **lab-api** running (healthy) · up 1h 27m · restarts 5 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 27m · restarts 5 · CPU 0.0% · mem 101 MiB of 256 MiB (39%)
- **research** running · up 1h 26m · restarts 5 · CPU 203.1% · mem 1804 MiB of 4608 MiB (39%)
- **trader** running (healthy) · up 15h 18m · restarts 0 · CPU 1.7% · mem 179 MiB of 256 MiB (70%)

## Disk
- data/: 5.81 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 184f63c (code 3d1c81f) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 02:56 UTC (0m ago) · HEAD last moved 10-17 02:48 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 02:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 02:55 UTC (2m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-17 02:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 02:56 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader ccbf64f8571b · Lab ccbf64f8571b · the same

## Research
- ON (default: default on) · queue 186 task(s), about 0.0 h · status 10-17 02:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T02:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"3d1c81f","commit":"184f63c","head_moved":"2026-10-17T02:48:45+00:00","last_fetch":"2026-10-17T02:56:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":5171},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":545952},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":459939},{"commit":null,"cpu_pct":60.83,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":504.0,"restarts":1,"service":"harvester","state":"running","uptime_s":9706},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":5237},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.1,"restarts":5,"service":"lab-sync","state":"running","uptime_s":5253},{"commit":null,"cpu_pct":203.1,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1804.3,"restarts":5,"service":"research","state":"running","uptime_s":5199},{"commit":"a21d6984b525","cpu_pct":1.66,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":178.8,"restarts":0,"service":"trader","state":"running","uptime_s":55097}],"cron":{"lab_ops":{"at":"2026-10-17T02:56:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T02:55:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-17T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.81,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":186,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T02:57:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ccbf64f8571b","bundle_pending":null,"lab_bundle":"ccbf64f8571b","last_ok":"2026-10-17T02:56:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
