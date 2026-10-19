# VPS · 2026-10-19 21:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 2m · restarts 3 · CPU 0.0% · mem 71 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 1d 4h · restarts 0 · CPU 2.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 2m · restarts 8 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 4h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 19h 41m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 4h 3m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 3m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 4h 2m · restarts 3 · CPU 0.0% · mem 293 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 9h 7m · restarts 0 · CPU 0.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 06ae39f (code a13e58e) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 21:17 UTC (0m ago) · HEAD last moved 10-19 21:10 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-19 21:17 UTC (0m ago), exit 0, 1.6 s
- lab_watchdog: last 10-19 21:15 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-19 21:07 UTC (10m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 21:17 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 8b6802273a13 · Lab 8b6802273a13 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 21:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T21:18:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a13e58e","commit":"06ae39f","head_moved":"2026-10-19T21:10:46+00:00","last_fetch":"2026-10-19T21:17:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":71.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":14535},{"commit":null,"cpu_pct":2.86,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":103958},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.4,"restarts":8,"service":"dashboard","state":"running","uptime_s":14566},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.8,"restarts":0,"service":"db","state":"running","uptime_s":103958},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.7,"restarts":10,"service":"harvester","state":"running","uptime_s":70899},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":14588},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.4,"restarts":3,"service":"lab-sync","state":"running","uptime_s":14617},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":293.3,"restarts":3,"service":"research","state":"running","uptime_s":14572},{"commit":"a21d6984b525","cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":32845}],"cron":{"lab_ops":{"at":"2026-10-19T21:17:04+00:00","exit":0,"seconds":1.6},"lab_watchdog":{"at":"2026-10-19T21:15:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-19T21:07:02+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T21:17:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8b6802273a13","bundle_pending":null,"lab_bundle":"8b6802273a13","last_ok":"2026-10-19T21:17:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
