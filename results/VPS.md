# VPS · 2026-10-21 22:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 29m · restarts 8 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 29m · restarts 21 · CPU 1.1% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 5h · restarts 0 · CPU 11.7% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 36m · restarts 5 · CPU 29.5% · mem 449 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 3h 29m · restarts 8 · CPU 42.7% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 29m · restarts 9 · CPU 0.0% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 3h 28m · restarts 9 · CPU 0.0% · mem 258 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1d 8h · restarts 0 · CPU 116.6% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ a2d4d99 (code b296461) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 21:59 UTC (0m ago) · HEAD last moved 10-21 21:55 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-21 21:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 22:00 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-21 21:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 21:59 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 22:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T22:00:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"b296461","commit":"a2d4d99","head_moved":"2026-10-21T21:55:15+00:00","last_fetch":"2026-10-21T21:59:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.7,"restarts":8,"service":"analyzer","state":"running","uptime_s":12553},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":279281},{"commit":null,"cpu_pct":1.1,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":21,"service":"dashboard","state":"running","uptime_s":12567},{"commit":null,"cpu_pct":11.69,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":279281},{"commit":null,"cpu_pct":29.52,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":448.8,"restarts":5,"service":"harvester","state":"running","uptime_s":5787},{"commit":null,"cpu_pct":42.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":8,"service":"lab-api","state":"running","uptime_s":12583},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":12593},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":258.1,"restarts":9,"service":"research","state":"running","uptime_s":12502},{"commit":"a21d6984b525","cpu_pct":116.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":116065}],"cron":{"lab_ops":{"at":"2026-10-21T21:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T22:00:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-21T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T22:00:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T21:59:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
