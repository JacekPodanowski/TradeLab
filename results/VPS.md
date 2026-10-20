# VPS · 2026-10-20 02:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 50m · restarts 4 · CPU 0.0% · mem 49 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 53m · restarts 9 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 0h · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 53m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 4 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 54m · restarts 4 · CPU 0.0% · mem 490 MiB of 5632 MiB (9%)
- **trader** running (healthy) · up 14h 0m · restarts 0 · CPU 51.4% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ fbddb3e (code 7c362c5) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 02:10 UTC (0m ago) · HEAD last moved 10-20 02:04 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 7c362c5 · dashboard 7c362c5 · lab-api 7c362c5 · lab-sync 7c362c5 · research 7c362c5 · trader a21d698 · main's code 7c362c5

## Cron
- lab_ops: last 10-20 02:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 02:10 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-20 02:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 02:10 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 413f6dc325db · Lab 413f6dc325db · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 02:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T02:11:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"7c362c5","commit":"fbddb3e","head_moved":"2026-10-20T02:04:04+00:00","last_fetch":"2026-10-20T02:10:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7c362c5","dashboard":"7c362c5","lab-api":"7c362c5","lab-sync":"7c362c5","research":"7c362c5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":49.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":3015},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":121539},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":9,"service":"dashboard","state":"running","uptime_s":3211},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.5,"restarts":0,"service":"db","state":"running","uptime_s":121539},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.4,"restarts":10,"service":"harvester","state":"running","uptime_s":88480},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.1,"restarts":4,"service":"lab-api","state":"running","uptime_s":3227},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":3254},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":489.6,"restarts":4,"service":"research","state":"running","uptime_s":3242},{"commit":"a21d6984b525","cpu_pct":51.43,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.4,"restarts":0,"service":"trader","state":"running","uptime_s":50426}],"cron":{"lab_ops":{"at":"2026-10-20T02:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T02:10:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-20T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T02:10:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"413f6dc325db","bundle_pending":null,"lab_bundle":"413f6dc325db","last_ok":"2026-10-20T02:10:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
