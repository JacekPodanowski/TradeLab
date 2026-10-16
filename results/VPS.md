# VPS · 2026-10-16 07:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23m · restarts 10 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 19m · restarts 3 · CPU 3.8% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 26m · restarts 10 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 27m · restarts 10 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 26m · restarts 10 · CPU 273.4% · mem 1364 MiB of 5632 MiB (24%)
- **trader** running (healthy) · up 19h 42m · restarts 0 · CPU 0.2% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ ce1ce45 (code a0df5c9) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-16 07:00 UTC (0m ago) · HEAD last moved 10-16 06:49 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer a0df5c9 · dashboard 7d3ab9f · lab-api a0df5c9 · lab-sync a0df5c9 · research a0df5c9 · trader a21d698 · main's code a0df5c9

## Cron
- lab_ops: last 10-16 07:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 07:00 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-16 06:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 07:00 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 79c5592437fe · Lab 79c5592437fe · the same

## Research
- ON (default: default on) · queue 174 task(s), about 0.0 h · status 10-16 07:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T07:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"a0df5c9","commit":"ce1ce45","head_moved":"2026-10-16T06:49:10+00:00","last_fetch":"2026-10-16T07:00:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a0df5c9","dashboard":"7d3ab9f","lab-api":"a0df5c9","lab-sync":"a0df5c9","research":"a0df5c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":10,"service":"analyzer","state":"running","uptime_s":1434},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":474192},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":388178},{"commit":null,"cpu_pct":3.76,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.2,"restarts":3,"service":"harvester","state":"running","uptime_s":1148},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":1615},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.3,"restarts":10,"service":"lab-sync","state":"running","uptime_s":1669},{"commit":null,"cpu_pct":273.44,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1364.0,"restarts":10,"service":"research","state":"running","uptime_s":1580},{"commit":"a21d6984b525","cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.0,"restarts":0,"service":"trader","state":"running","uptime_s":70973}],"cron":{"lab_ops":{"at":"2026-10-16T07:00:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T07:00:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-16T06:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":174,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T07:00:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"79c5592437fe","bundle_pending":null,"lab_bundle":"79c5592437fe","last_ok":"2026-10-16T07:00:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
