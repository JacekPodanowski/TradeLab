# VPS · 2026-10-20 01:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 4 · CPU 0.0% · mem 49 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 9h · restarts 0 · CPU 2.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 9 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 23h 50m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 9m · restarts 4 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 4 · CPU 0.0% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 10m · restarts 4 · CPU 202.0% · mem 1422 MiB of 5632 MiB (25%)
- **trader** running (healthy) · up 13h 16m · restarts 0 · CPU 0.9% · mem 178 MiB of 512 MiB (35%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ eba29bd (code 7c362c5) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-20 01:26 UTC (0m ago) · HEAD last moved 10-20 01:16 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7c362c5 · dashboard 7c362c5 · lab-api 7c362c5 · lab-sync 7c362c5 · research 7c362c5 · trader a21d698 · main's code 7c362c5

## Cron
- lab_ops: last 10-20 01:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 01:25 UTC (2m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-20 01:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 01:26 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 413f6dc325db · Lab 413f6dc325db · the same

## Research
- ON (default: default on) · queue 109 task(s), about 0.1 h · status 10-20 01:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T01:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"7c362c5","commit":"eba29bd","head_moved":"2026-10-20T01:16:55+00:00","last_fetch":"2026-10-20T01:26:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7c362c5","dashboard":"7c362c5","lab-api":"7c362c5","lab-sync":"7c362c5","research":"7c362c5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":49.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":376},{"commit":null,"cpu_pct":2.59,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":118899},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":9,"service":"dashboard","state":"running","uptime_s":571},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.4,"restarts":0,"service":"db","state":"running","uptime_s":118899},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":85840},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.1,"restarts":4,"service":"lab-api","state":"running","uptime_s":588},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.5,"restarts":4,"service":"lab-sync","state":"running","uptime_s":615},{"commit":null,"cpu_pct":202.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1422.3,"restarts":4,"service":"research","state":"running","uptime_s":602},{"commit":"a21d6984b525","cpu_pct":0.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":177.6,"restarts":0,"service":"trader","state":"running","uptime_s":47787}],"cron":{"lab_ops":{"at":"2026-10-20T01:26:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T01:25:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-20T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":109,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T01:26:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"413f6dc325db","bundle_pending":null,"lab_bundle":"413f6dc325db","last_ok":"2026-10-20T01:26:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
