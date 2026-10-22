# VPS · 2026-10-22 02:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 38m · restarts 8 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 38m · restarts 21 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 45m · restarts 6 · CPU 3.0% · mem 453 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 7h 38m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 7h 38m · restarts 9 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 7h 37m · restarts 9 · CPU 0.0% · mem 430 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ a2ec50d (code b296461) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-22 02:08 UTC (0m ago) · HEAD last moved 10-22 02:06 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-22 02:08 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 02:05 UTC (4m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-22 02:07 UTC (2m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 02:08 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 5d18b913f33c · Lab 5d18b913f33c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 02:08 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T02:09:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"b296461","commit":"a2ec50d","head_moved":"2026-10-22T02:06:08+00:00","last_fetch":"2026-10-22T02:08:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":160.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":27493},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":294220},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":21,"service":"dashboard","state":"running","uptime_s":27506},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":294220},{"commit":null,"cpu_pct":2.96,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":453.4,"restarts":6,"service":"harvester","state":"running","uptime_s":13522},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":27522},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.0,"restarts":9,"service":"lab-sync","state":"running","uptime_s":27532},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":430.2,"restarts":9,"service":"research","state":"running","uptime_s":27441},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.7,"restarts":0,"service":"trader","state":"running","uptime_s":131004}],"cron":{"lab_ops":{"at":"2026-10-22T02:08:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T02:05:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-22T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T02:08:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5d18b913f33c","bundle_pending":null,"lab_bundle":"5d18b913f33c","last_ok":"2026-10-22T02:08:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
