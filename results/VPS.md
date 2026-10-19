# VPS · 2026-10-19 19:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 1m · restarts 3 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 1d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 1m · restarts 8 · CPU 0.5% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 2h · restarts 0 · CPU 11.6% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 17h 40m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 2m · restarts 3 · CPU 51.0% · mem 74 MiB of 256 MiB (29%)
- **lab-sync** running · up 2h 2m · restarts 3 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 2h 1m · restarts 3 · CPU 0.1% · mem 250 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 7h 6m · restarts 0 · CPU 0.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ c030de0 (code a13e58e) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-19 19:16 UTC (0m ago) · HEAD last moved 10-19 19:04 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-19 19:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 19:15 UTC (1m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-19 19:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 19:16 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 8b6802273a13 · Lab 8b6802273a13 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 19:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T19:17:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"a13e58e","commit":"c030de0","head_moved":"2026-10-19T19:04:39+00:00","last_fetch":"2026-10-19T19:16:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.9,"restarts":3,"service":"analyzer","state":"running","uptime_s":7276},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":96699},{"commit":null,"cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":8,"service":"dashboard","state":"running","uptime_s":7307},{"commit":null,"cpu_pct":11.6,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.1,"restarts":0,"service":"db","state":"running","uptime_s":96699},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.7,"restarts":10,"service":"harvester","state":"running","uptime_s":63639},{"commit":null,"cpu_pct":51.02,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":7329},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":7358},{"commit":null,"cpu_pct":0.1,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":250.0,"restarts":3,"service":"research","state":"running","uptime_s":7313},{"commit":"a21d6984b525","cpu_pct":0.71,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":25586}],"cron":{"lab_ops":{"at":"2026-10-19T19:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T19:15:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-19T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T19:16:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8b6802273a13","bundle_pending":null,"lab_bundle":"8b6802273a13","last_ok":"2026-10-19T19:16:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
