# VPS · 2026-10-21 23:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 4m · restarts 8 · CPU 0.0% · mem 157 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 7h · restarts 0 · CPU 3.4% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 4m · restarts 21 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 7h · restarts 0 · CPU 0.8% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 11m · restarts 6 · CPU 5.1% · mem 392 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 5h 4m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 4m · restarts 9 · CPU 107.1% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 5h 3m · restarts 9 · CPU 0.2% · mem 296 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1d 9h · restarts 0 · CPU 75.5% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ f9f7122 (code b296461) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 23:34 UTC (1m ago) · HEAD last moved 10-21 23:29 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-21 23:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 23:35 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-21 23:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 23:35 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 23:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T23:35:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"b296461","commit":"f9f7122","head_moved":"2026-10-21T23:29:51+00:00","last_fetch":"2026-10-21T23:34:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":157.2,"restarts":8,"service":"analyzer","state":"running","uptime_s":18252},{"commit":null,"cpu_pct":3.4,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":284979},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":21,"service":"dashboard","state":"running","uptime_s":18265},{"commit":null,"cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":284979},{"commit":null,"cpu_pct":5.1,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":391.8,"restarts":6,"service":"harvester","state":"running","uptime_s":4281},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":18281},{"commit":null,"cpu_pct":107.1,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":18291},{"commit":null,"cpu_pct":0.17,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":296.0,"restarts":9,"service":"research","state":"running","uptime_s":18200},{"commit":"a21d6984b525","cpu_pct":75.55,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":121763}],"cron":{"lab_ops":{"at":"2026-10-21T23:34:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T23:35:02+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-21T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T23:34:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T23:35:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
