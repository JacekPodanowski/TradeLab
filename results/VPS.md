# VPS · 2026-10-13 12:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 4m · restarts 28 · CPU 0.0% · mem 472 MiB of 768 MiB (61%)
- **autoheal** running (healthy) · up 2d 17h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 17h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 13h 30m · restarts 5 · CPU 0.0% · mem 136 MiB of 1024 MiB (13%)
- **lab-api** running (healthy) · up 11h 7m · restarts 22 · CPU 1.6% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 11h 8m · restarts 28 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 11h 7m · restarts 29 · CPU 0.1% · mem 1007 MiB of 5632 MiB (18%)
- **trader** running (healthy) · up 1d 9h · restarts 0 · CPU 0.4% · mem 73 MiB of 256 MiB (28%)

## Disk
- data/: 5.2 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 2635033 (code 3029cde) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-13 12:25 UTC (0m ago) · HEAD last moved 10-13 12:12 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 12:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 12:25 UTC (1m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-13 12:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 12:25 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 68576c123c57 · Lab 68576c123c57 · the same

## Research
- ON (default: default on) · queue 51 task(s), about 0.0 h · status 10-13 12:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 12:24:05 UTC (7×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-13T12:26:03+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"3029cde","commit":"2635033","head_moved":"2026-10-13T12:12:46+00:00","last_fetch":"2026-10-13T12:25:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":471.8,"restarts":28,"service":"analyzer","state":"running","uptime_s":39888},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":234492},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.9,"restarts":0,"service":"db","state":"running","uptime_s":148479},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":136.1,"restarts":5,"service":"harvester","state":"running","uptime_s":48610},{"commit":null,"cpu_pct":1.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":22,"service":"lab-api","state":"running","uptime_s":40072},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.2,"restarts":28,"service":"lab-sync","state":"running","uptime_s":40097},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1007.0,"restarts":29,"service":"research","state":"running","uptime_s":40054},{"commit":"1a80d4ccc6b8","cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.8,"restarts":0,"service":"trader","state":"running","uptime_s":119867}],"cron":{"lab_ops":{"at":"2026-10-13T12:25:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T12:25:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-13T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.2,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{"tradelab-research":{"count":7,"last":"2026-10-13 12:24:05","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":0.0,"queue_tasks":51,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T12:25:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"68576c123c57","bundle_pending":null,"lab_bundle":"68576c123c57","last_ok":"2026-10-13T12:25:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
