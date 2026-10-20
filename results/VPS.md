# VPS · 2026-10-20 00:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 12m · restarts 3 · CPU 0.0% · mem 143 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 12m · restarts 8 · CPU 1.0% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 22h 51m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 7h 13m · restarts 3 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 7h 13m · restarts 3 · CPU 0.0% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 7h 12m · restarts 3 · CPU 0.0% · mem 372 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 12h 17m · restarts 0 · CPU 1.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ fc65316 (code a13e58e) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 00:27 UTC (0m ago) · HEAD last moved 10-20 00:19 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-20 00:27 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 00:25 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-20 00:07 UTC (20m ago), exit 0, 3.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 00:27 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 6870a50a77cb · Lab 6870a50a77cb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 00:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T00:28:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a13e58e","commit":"fc65316","head_moved":"2026-10-20T00:19:24+00:00","last_fetch":"2026-10-20T00:27:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":142.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":25936},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":115359},{"commit":null,"cpu_pct":1.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.0,"restarts":8,"service":"dashboard","state":"running","uptime_s":25967},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":115359},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":82300},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":25990},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":26018},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":372.1,"restarts":3,"service":"research","state":"running","uptime_s":25973},{"commit":"a21d6984b525","cpu_pct":1.29,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.6,"restarts":0,"service":"trader","state":"running","uptime_s":44247}],"cron":{"lab_ops":{"at":"2026-10-20T00:27:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T00:25:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-20T00:07:05+00:00","exit":0,"seconds":3.4}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T00:27:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6870a50a77cb","bundle_pending":null,"lab_bundle":"6870a50a77cb","last_ok":"2026-10-20T00:27:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
