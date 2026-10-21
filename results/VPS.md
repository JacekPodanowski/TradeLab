# VPS · 2026-10-21 15:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 13m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 23h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 15m · restarts 19 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 23h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 1h 20m · restarts 2 · CPU 2.5% · mem 446 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 1h 15m · restarts 6 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 1h 16m · restarts 7 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 15m · restarts 7 · CPU 0.0% · mem 217 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.4% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 5f91fa9 (code 79582a7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 15:43 UTC (0m ago) · HEAD last moved 10-21 15:31 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 15:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 15:40 UTC (4m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-21 15:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 15:43 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 15:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T15:44:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"79582a7","commit":"5f91fa9","head_moved":"2026-10-21T15:31:13+00:00","last_fetch":"2026-10-21T15:43:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":4386},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":256719},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":19,"service":"dashboard","state":"running","uptime_s":4537},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.4,"restarts":0,"service":"db","state":"running","uptime_s":256719},{"commit":null,"cpu_pct":2.51,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":446.3,"restarts":2,"service":"harvester","state":"running","uptime_s":4839},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":6,"service":"lab-api","state":"running","uptime_s":4559},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.5,"restarts":7,"service":"lab-sync","state":"running","uptime_s":4562},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":217.0,"restarts":7,"service":"research","state":"running","uptime_s":4521},{"commit":"a21d6984b525","cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":93504}],"cron":{"lab_ops":{"at":"2026-10-21T15:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T15:40:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-21T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T15:43:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T15:43:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
