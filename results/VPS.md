# VPS · 2026-10-20 12:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 7 · CPU 0.0% · mem 49 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 12 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 20h · restarts 0 · CPU 7.7% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 11h · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 21m · restarts 7 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 7 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 20m · restarts 7 · CPU 0.0% · mem 170 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.1 of 95.8 GB used

## Checkout
- main @ c56e656 (code cd74bd8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 12:37 UTC (0m ago) · HEAD last moved 10-20 12:32 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer cd74bd8 · dashboard cd74bd8 · lab-api cd74bd8 · lab-sync cd74bd8 · research cd74bd8 · trader a21d698 · main's code cd74bd8

## Cron
- lab_ops: last 10-20 12:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 12:35 UTC (2m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-20 12:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 12:37 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 12:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T12:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"cd74bd8","commit":"c56e656","head_moved":"2026-10-20T12:32:17+00:00","last_fetch":"2026-10-20T12:37:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd74bd8","dashboard":"cd74bd8","lab-api":"cd74bd8","lab-sync":"cd74bd8","research":"cd74bd8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":49.1,"restarts":7,"service":"analyzer","state":"running","uptime_s":1036},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":159159},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":12,"service":"dashboard","state":"running","uptime_s":1268},{"commit":null,"cpu_pct":7.67,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":159159},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":126100},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":1279},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.0,"restarts":7,"service":"lab-sync","state":"running","uptime_s":1300},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":170.4,"restarts":7,"service":"research","state":"running","uptime_s":1218},{"commit":"a21d6984b525","cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":203.1,"restarts":0,"service":"trader","state":"running","uptime_s":88047}],"cron":{"lab_ops":{"at":"2026-10-20T12:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T12:35:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-20T12:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T12:37:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T12:37:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
