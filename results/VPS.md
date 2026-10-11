# VPS · 2026-10-11 19:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 12 · CPU 0.0% · mem 147 MiB of 768 MiB (19%)
- **autoheal** running (healthy) · up 1d 0h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 37m · restarts 0 · CPU 2.1% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 10h 33m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 10m · restarts 6 · CPU 3.7% · mem 71 MiB of 256 MiB (28%)
- **lab-sync** running · up 10m · restarts 12 · CPU 88.1% · mem 72 MiB of 256 MiB (28%)
- **research** running · up 9m · restarts 12 · CPU 0.1% · mem 95 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 1h 40m · restarts 0 · CPU 47.3% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 3.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.2 of 95.8 GB used

## Checkout
- main @ 7080e4b (code 454174f) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-11 19:49 UTC (-1m ago) · HEAD last moved 10-11 19:49 UTC (-1m ago)
- lock files: none

## Code each service runs
- analyzer 454174f · dashboard 7d3ab9f · lab-api 454174f · lab-sync 454174f · research 454174f · trader b62f120 · main's code 454174f

## Cron
- lab_ops: last 10-11 19:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 19:45 UTC (4m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-11 19:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 19:49 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader af200bcd0e1d · Lab af200bcd0e1d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 19:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T19:49:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"454174f","commit":"7080e4b","head_moved":"2026-10-11T19:49:04+00:00","last_fetch":"2026-10-11T19:49:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"454174f","dashboard":"7d3ab9f","lab-api":"454174f","lab-sync":"454174f","research":"454174f","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":146.9,"restarts":12,"service":"analyzer","state":"running","uptime_s":488},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":88272},{"commit":null,"cpu_pct":2.08,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.2,"restarts":0,"service":"db","state":"running","uptime_s":2259},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":38000},{"commit":null,"cpu_pct":3.74,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.3,"restarts":6,"service":"lab-api","state":"running","uptime_s":619},{"commit":null,"cpu_pct":88.12,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":72.5,"restarts":12,"service":"lab-sync","state":"running","uptime_s":624},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":95.4,"restarts":12,"service":"research","state":"running","uptime_s":569},{"commit":"b62f12030ea2","cpu_pct":47.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.4,"restarts":0,"service":"trader","state":"running","uptime_s":6058}],"cron":{"lab_ops":{"at":"2026-10-11T19:48:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T19:45:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-11T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.2},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T19:48:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"af200bcd0e1d","bundle_pending":null,"lab_bundle":"af200bcd0e1d","last_ok":"2026-10-11T19:49:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
