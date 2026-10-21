# VPS · 2026-10-21 16:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 46m · restarts 6 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 23h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 1h 48m · restarts 19 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 23h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (33%)
- **harvester** running · up 1h 53m · restarts 2 · CPU 3.3% · mem 438 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 1h 49m · restarts 6 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 49m · restarts 7 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 1h 48m · restarts 7 · CPU 0.0% · mem 214 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 1.5% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 5353ca7 (code 79582a7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 16:16 UTC (0m ago) · HEAD last moved 10-21 16:02 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 16:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 16:15 UTC (2m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-21 16:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 16:16 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 16:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T16:17:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"79582a7","commit":"5353ca7","head_moved":"2026-10-21T16:02:45+00:00","last_fetch":"2026-10-21T16:16:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.7,"restarts":6,"service":"analyzer","state":"running","uptime_s":6368},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":258702},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":19,"service":"dashboard","state":"running","uptime_s":6520},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.6,"restarts":0,"service":"db","state":"running","uptime_s":258702},{"commit":null,"cpu_pct":3.27,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":437.6,"restarts":2,"service":"harvester","state":"running","uptime_s":6822},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":6,"service":"lab-api","state":"running","uptime_s":6542},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.1,"restarts":7,"service":"lab-sync","state":"running","uptime_s":6545},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":214.2,"restarts":7,"service":"research","state":"running","uptime_s":6504},{"commit":"a21d6984b525","cpu_pct":1.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.4,"restarts":0,"service":"trader","state":"running","uptime_s":95487}],"cron":{"lab_ops":{"at":"2026-10-21T16:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T16:15:01+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-21T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T16:16:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T16:16:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
