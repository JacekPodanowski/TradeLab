# VPS · 2026-10-16 11:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 0 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 4d 16h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (9%)
- **harvester** running · up 23m · restarts 1 · CPU 6.2% · mem 379 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 0m · restarts 0 · CPU 0.4% · mem 59 MiB of 256 MiB (23%)
- **lab-sync** running · up 0m · restarts 0 · CPU 0.0% · mem 47 MiB of 256 MiB (18%)
- **research** running · up 0m · restarts 0 · CPU 112.3% · mem 87 MiB of 4608 MiB (2%)
- **trader** running (healthy) · up 0m · restarts 0 · CPU 2.0% · mem 59 MiB of 256 MiB (23%)

## Disk
- data/: 5.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 817209d (code 4da896f) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 11:38 UTC (0m ago) · HEAD last moved 10-16 11:38 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 4da896f · dashboard 7d3ab9f · lab-api 4da896f · lab-sync 4da896f · research 4da896f · trader a21d698 · main's code 4da896f

## Cron
- lab_ops: last 10-16 11:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 11:35 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-16 11:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · OFFLINE (lab-sync saw it 10-16 11:37 UTC (1m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader e81c99b1e327 · Lab e81c99b1e327 · the same

## Research
- ON (default: default on) · queue 340 task(s), about 0.2 h · status 10-16 11:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T11:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4da896f","commit":"817209d","head_moved":"2026-10-16T11:38:52+00:00","last_fetch":"2026-10-16T11:38:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4da896f","dashboard":"7d3ab9f","lab-api":"4da896f","lab-sync":"4da896f","research":"4da896f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.6,"restarts":0,"service":"analyzer","state":"running","uptime_s":16},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":490872},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":0,"service":"db","state":"running","uptime_s":404858},{"commit":null,"cpu_pct":6.15,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":379.3,"restarts":1,"service":"harvester","state":"running","uptime_s":1421},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.9,"restarts":0,"service":"lab-api","state":"running","uptime_s":16},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":46.7,"restarts":0,"service":"lab-sync","state":"running","uptime_s":16},{"commit":null,"cpu_pct":112.34,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":87.1,"restarts":0,"service":"research","state":"running","uptime_s":16},{"commit":"a21d6984b525","cpu_pct":2.0,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.6,"restarts":0,"service":"trader","state":"running","uptime_s":16}],"cron":{"lab_ops":{"at":"2026-10-16T11:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T11:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-16T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":0.2,"queue_tasks":340,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T11:38:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e81c99b1e327","bundle_pending":null,"lab_bundle":"e81c99b1e327","last_ok":"2026-10-16T11:37:54+00:00","mode":"<hidden>","online":false,"orders":0,"positions":1,"role":"primary"}}
```
