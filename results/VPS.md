# VPS · 2026-10-21 21:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 7m · restarts 8 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 5h · restarts 0 · CPU 4.7% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 7m · restarts 21 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 5h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 14m · restarts 5 · CPU 11.6% · mem 448 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 3h 7m · restarts 8 · CPU 1.3% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 7m · restarts 9 · CPU 0.0% · mem 117 MiB of 256 MiB (46%)
- **research** running · up 3h 6m · restarts 9 · CPU 115.7% · mem 855 MiB of 5632 MiB (15%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 0.3% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ fcf3bbc (code b296461) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-21 21:37 UTC (0m ago) · HEAD last moved 10-21 21:23 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-21 21:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 21:35 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-21 21:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 21:37 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 21:37 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T21:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"b296461","commit":"fcf3bbc","head_moved":"2026-10-21T21:23:33+00:00","last_fetch":"2026-10-21T21:37:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.7,"restarts":8,"service":"analyzer","state":"running","uptime_s":11233},{"commit":null,"cpu_pct":4.72,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":277960},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":21,"service":"dashboard","state":"running","uptime_s":11246},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":277960},{"commit":null,"cpu_pct":11.55,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":448.4,"restarts":5,"service":"harvester","state":"running","uptime_s":4466},{"commit":null,"cpu_pct":1.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":8,"service":"lab-api","state":"running","uptime_s":11262},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":117.0,"restarts":9,"service":"lab-sync","state":"running","uptime_s":11272},{"commit":null,"cpu_pct":115.71,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":854.7,"restarts":9,"service":"research","state":"running","uptime_s":11181},{"commit":"a21d6984b525","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":114744}],"cron":{"lab_ops":{"at":"2026-10-21T21:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T21:35:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-21T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T21:37:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T21:37:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
