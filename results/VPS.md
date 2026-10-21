# VPS · 2026-10-21 15:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 51m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 53m · restarts 19 · CPU 0.5% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 22h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 58m · restarts 2 · CPU 2.0% · mem 391 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 53m · restarts 6 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 54m · restarts 7 · CPU 0.0% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 53m · restarts 7 · CPU 0.0% · mem 198 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.3% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ df0c590 (code 79582a7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 15:21 UTC (0m ago) · HEAD last moved 10-21 15:15 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 15:21 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 15:20 UTC (1m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-21 15:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 15:21 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 15:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T15:22:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"79582a7","commit":"df0c590","head_moved":"2026-10-21T15:15:28+00:00","last_fetch":"2026-10-21T15:21:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":3065},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":255399},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":19,"service":"dashboard","state":"running","uptime_s":3216},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.3,"restarts":0,"service":"db","state":"running","uptime_s":255399},{"commit":null,"cpu_pct":1.96,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":391.3,"restarts":2,"service":"harvester","state":"running","uptime_s":3518},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":6,"service":"lab-api","state":"running","uptime_s":3238},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.3,"restarts":7,"service":"lab-sync","state":"running","uptime_s":3241},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":197.7,"restarts":7,"service":"research","state":"running","uptime_s":3200},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":92183}],"cron":{"lab_ops":{"at":"2026-10-21T15:21:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T15:20:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-21T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T15:21:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T15:21:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
