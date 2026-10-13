# VPS · 2026-10-13 11:31 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 9m · restarts 28 · CPU 0.0% · mem 418 MiB of 768 MiB (54%)
- **autoheal** running (healthy) · up 2d 16h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 16h · restarts 0 · CPU 0.1% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 12h 35m · restarts 5 · CPU 23.5% · mem 641 MiB of 1024 MiB (63%)
- **lab-api** running (healthy) · up 10h 12m · restarts 22 · CPU 67.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 13m · restarts 28 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 10h 12m · restarts 29 · CPU 1.0% · mem 414 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 1d 8h · restarts 0 · CPU 68.0% · mem 75 MiB of 256 MiB (29%)

## Disk
- data/: 5.19 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ a5967ee (code 3029cde) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-13 11:31 UTC (0m ago) · HEAD last moved 10-13 11:25 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 11:30 UTC (1m ago), exit 0, 1.5 s
- lab_watchdog: last 10-13 11:30 UTC (0m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-13 11:07 UTC (24m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 11:30 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9490799255a6 · Lab 5b97ddb3d805 · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 11:30 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T11:31:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"3029cde","commit":"a5967ee","head_moved":"2026-10-13T11:25:47+00:00","last_fetch":"2026-10-13T11:31:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":418.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":36588},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":231193},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":23.0,"restarts":0,"service":"db","state":"running","uptime_s":145180},{"commit":null,"cpu_pct":23.48,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":640.9,"restarts":5,"service":"harvester","state":"running","uptime_s":45311},{"commit":null,"cpu_pct":67.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.4,"restarts":22,"service":"lab-api","state":"running","uptime_s":36772},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.7,"restarts":28,"service":"lab-sync","state":"running","uptime_s":36798},{"commit":null,"cpu_pct":0.96,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":414.4,"restarts":29,"service":"research","state":"running","uptime_s":36755},{"commit":"1a80d4ccc6b8","cpu_pct":68.02,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.4,"restarts":0,"service":"trader","state":"running","uptime_s":116568}],"cron":{"lab_ops":{"at":"2026-10-13T11:30:03+00:00","exit":0,"seconds":1.5},"lab_watchdog":{"at":"2026-10-13T11:30:05+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-13T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.19,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T11:30:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9490799255a6","bundle_pending":null,"lab_bundle":"5b97ddb3d805","last_ok":"2026-10-13T11:30:58+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
