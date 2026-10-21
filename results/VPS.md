# VPS · 2026-10-21 06:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 31m · restarts 3 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 34m · restarts 16 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 14h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 8h 34m · restarts 0 · CPU 4.8% · mem 464 MiB of 1024 MiB (45%)
- **lab-api** running (healthy) · up 4h 34m · restarts 3 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 35m · restarts 4 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 4h 33m · restarts 4 · CPU 0.0% · mem 662 MiB of 5632 MiB (12%)
- **trader** running (healthy) · up 17h 11m · restarts 0 · CPU 0.4% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 297d111 (code d1b79a5) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-21 06:56 UTC (0m ago) · HEAD last moved 10-21 06:49 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 06:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 06:55 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-21 06:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 06:56 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 06:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T06:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"d1b79a5","commit":"297d111","head_moved":"2026-10-21T06:49:12+00:00","last_fetch":"2026-10-21T06:56:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":16272},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":225099},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":16,"service":"dashboard","state":"running","uptime_s":16467},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":225099},{"commit":null,"cpu_pct":4.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":464.5,"restarts":0,"service":"harvester","state":"running","uptime_s":30890},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":16484},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.9,"restarts":4,"service":"lab-sync","state":"running","uptime_s":16524},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":661.6,"restarts":4,"service":"research","state":"running","uptime_s":16422},{"commit":"a21d6984b525","cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.5,"restarts":0,"service":"trader","state":"running","uptime_s":61883}],"cron":{"lab_ops":{"at":"2026-10-21T06:56:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T06:55:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-21T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T06:56:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T06:56:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
