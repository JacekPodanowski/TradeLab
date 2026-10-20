# VPS · 2026-10-20 01:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 4 · CPU 0.0% · mem 49 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20m · restarts 9 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 0h · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 20m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 4 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 21m · restarts 4 · CPU 131.2% · mem 1762 MiB of 5632 MiB (31%)
- **trader** running (healthy) · up 13h 27m · restarts 0 · CPU 1.0% · mem 176 MiB of 512 MiB (34%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ fb29b0c (code 7c362c5) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 01:37 UTC (0m ago) · HEAD last moved 10-20 01:32 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 7c362c5 · dashboard 7c362c5 · lab-api 7c362c5 · lab-sync 7c362c5 · research 7c362c5 · trader a21d698 · main's code 7c362c5

## Cron
- lab_ops: last 10-20 01:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 01:35 UTC (3m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-20 01:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 01:37 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 413f6dc325db · Lab 413f6dc325db · the same

## Research
- ON (default: default on) · queue 35 task(s), about 0.0 h · status 10-20 01:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T01:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7c362c5","commit":"fb29b0c","head_moved":"2026-10-20T01:32:37+00:00","last_fetch":"2026-10-20T01:37:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7c362c5","dashboard":"7c362c5","lab-api":"7c362c5","lab-sync":"7c362c5","research":"7c362c5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":49.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":1036},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":119560},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":9,"service":"dashboard","state":"running","uptime_s":1232},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.4,"restarts":0,"service":"db","state":"running","uptime_s":119560},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":86500},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.1,"restarts":4,"service":"lab-api","state":"running","uptime_s":1248},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":1275},{"commit":null,"cpu_pct":131.15,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1762.3,"restarts":4,"service":"research","state":"running","uptime_s":1262},{"commit":"a21d6984b525","cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":176.4,"restarts":0,"service":"trader","state":"running","uptime_s":48447}],"cron":{"lab_ops":{"at":"2026-10-20T01:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T01:35:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-20T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":35,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T01:38:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"413f6dc325db","bundle_pending":null,"lab_bundle":"413f6dc325db","last_ok":"2026-10-20T01:37:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
