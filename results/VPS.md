# VPS · 2026-10-21 14:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 19 · CPU 2.7% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 22h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 14m · restarts 2 · CPU 3.1% · mem 416 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 9m · restarts 6 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 7 · CPU 0.0% · mem 91 MiB of 256 MiB (35%)
- **research** running · up 9m · restarts 7 · CPU 0.1% · mem 176 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.3% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 969386f (code 79582a7) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-21 14:37 UTC (0m ago) · HEAD last moved 10-21 14:28 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 14:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 14:35 UTC (2m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-21 14:07 UTC (31m ago), exit 0, 0.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 14:37 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 14:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T14:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"79582a7","commit":"969386f","head_moved":"2026-10-21T14:28:12+00:00","last_fetch":"2026-10-21T14:37:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":426},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":252759},{"commit":null,"cpu_pct":2.73,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":19,"service":"dashboard","state":"running","uptime_s":577},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.3,"restarts":0,"service":"db","state":"running","uptime_s":252759},{"commit":null,"cpu_pct":3.11,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":415.5,"restarts":2,"service":"harvester","state":"running","uptime_s":879},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":6,"service":"lab-api","state":"running","uptime_s":599},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.6,"restarts":7,"service":"lab-sync","state":"running","uptime_s":602},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":176.3,"restarts":7,"service":"research","state":"running","uptime_s":561},{"commit":"a21d6984b525","cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.6,"restarts":0,"service":"trader","state":"running","uptime_s":89544}],"cron":{"lab_ops":{"at":"2026-10-21T14:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T14:35:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-21T14:07:02+00:00","exit":0,"seconds":0.5}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T14:37:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T14:37:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
