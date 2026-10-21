# VPS · 2026-10-21 16:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 8m · restarts 6 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 0h · restarts 0 · CPU 3.6% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 10m · restarts 19 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 15m · restarts 3 · CPU 1.9% · mem 396 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 2h 10m · restarts 6 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 11m · restarts 7 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 2h 10m · restarts 7 · CPU 0.0% · mem 223 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 0.5% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 5fb8a9d (code 79582a7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 16:38 UTC (0m ago) · HEAD last moved 10-21 16:34 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 16:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 16:35 UTC (4m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-21 16:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 16:38 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 16:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T16:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"79582a7","commit":"5fb8a9d","head_moved":"2026-10-21T16:34:07+00:00","last_fetch":"2026-10-21T16:38:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.7,"restarts":6,"service":"analyzer","state":"running","uptime_s":7685},{"commit":null,"cpu_pct":3.61,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":260019},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":19,"service":"dashboard","state":"running","uptime_s":7836},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":260019},{"commit":null,"cpu_pct":1.91,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":396.3,"restarts":3,"service":"harvester","state":"running","uptime_s":934},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.0,"restarts":6,"service":"lab-api","state":"running","uptime_s":7858},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.9,"restarts":7,"service":"lab-sync","state":"running","uptime_s":7862},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":222.6,"restarts":7,"service":"research","state":"running","uptime_s":7820},{"commit":"a21d6984b525","cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.4,"restarts":0,"service":"trader","state":"running","uptime_s":96803}],"cron":{"lab_ops":{"at":"2026-10-21T16:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T16:35:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-21T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T16:38:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T16:38:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
