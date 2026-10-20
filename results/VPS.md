# VPS · 2026-10-20 02:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 39m · restarts 4 · CPU 0.0% · mem 49 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 42m · restarts 9 · CPU 0.4% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 0h · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 42m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 4 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 43m · restarts 4 · CPU 0.1% · mem 498 MiB of 5632 MiB (9%)
- **trader** running (healthy) · up 13h 49m · restarts 0 · CPU 25.9% · mem 176 MiB of 512 MiB (34%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ f6ece8f (code 7c362c5) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 01:59 UTC (0m ago) · HEAD last moved 10-20 01:48 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 7c362c5 · dashboard 7c362c5 · lab-api 7c362c5 · lab-sync 7c362c5 · research 7c362c5 · trader a21d698 · main's code 7c362c5

## Cron
- lab_ops: last 10-20 01:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 02:00 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-20 01:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 01:59 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 413f6dc325db · Lab 413f6dc325db · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 01:58 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T02:00:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"7c362c5","commit":"f6ece8f","head_moved":"2026-10-20T01:48:18+00:00","last_fetch":"2026-10-20T01:59:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7c362c5","dashboard":"7c362c5","lab-api":"7c362c5","lab-sync":"7c362c5","research":"7c362c5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":49.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":2356},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":120880},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":9,"service":"dashboard","state":"running","uptime_s":2552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.5,"restarts":0,"service":"db","state":"running","uptime_s":120880},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.4,"restarts":10,"service":"harvester","state":"running","uptime_s":87821},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.1,"restarts":4,"service":"lab-api","state":"running","uptime_s":2568},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.7,"restarts":4,"service":"lab-sync","state":"running","uptime_s":2595},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":497.8,"restarts":4,"service":"research","state":"running","uptime_s":2583},{"commit":"a21d6984b525","cpu_pct":25.85,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":176.5,"restarts":0,"service":"trader","state":"running","uptime_s":49767}],"cron":{"lab_ops":{"at":"2026-10-20T01:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T02:00:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-20T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T01:58:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"413f6dc325db","bundle_pending":null,"lab_bundle":"413f6dc325db","last_ok":"2026-10-20T01:59:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
