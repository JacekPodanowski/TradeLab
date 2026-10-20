# VPS · 2026-10-20 13:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 12m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 16m · restarts 12 · CPU 54.0% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 21h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 1d 11h · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 16m · restarts 7 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 16m · restarts 7 · CPU 0.2% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 15m · restarts 7 · CPU 103.0% · mem 216 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.2% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.1 of 95.8 GB used

## Checkout
- main @ 946261f (code cd74bd8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 13:32 UTC (0m ago) · HEAD last moved 10-20 13:19 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer cd74bd8 · dashboard cd74bd8 · lab-api cd74bd8 · lab-sync cd74bd8 · research cd74bd8 · trader a21d698 · main's code cd74bd8

## Cron
- lab_ops: last 10-20 13:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 13:30 UTC (2m ago), exit 0, 3.5 s
- trader_autodeploy: last 10-20 13:07 UTC (25m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 13:32 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 13:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T13:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"cd74bd8","commit":"946261f","head_moved":"2026-10-20T13:19:55+00:00","last_fetch":"2026-10-20T13:32:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd74bd8","dashboard":"cd74bd8","lab-api":"cd74bd8","lab-sync":"cd74bd8","research":"cd74bd8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":7,"service":"analyzer","state":"running","uptime_s":4335},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":162459},{"commit":null,"cpu_pct":54.04,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":12,"service":"dashboard","state":"running","uptime_s":4567},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.0,"restarts":0,"service":"db","state":"running","uptime_s":162459},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":129399},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":7,"service":"lab-api","state":"running","uptime_s":4578},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.7,"restarts":7,"service":"lab-sync","state":"running","uptime_s":4600},{"commit":null,"cpu_pct":102.96,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":216.5,"restarts":7,"service":"research","state":"running","uptime_s":4517},{"commit":"a21d6984b525","cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.0,"restarts":0,"service":"trader","state":"running","uptime_s":91346}],"cron":{"lab_ops":{"at":"2026-10-20T13:32:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T13:30:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-10-20T13:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T13:32:30+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T13:32:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
