# VPS · 2026-10-19 16:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 45m · restarts 2 · CPU 0.0% · mem 72 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 23h 55m · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 48m · restarts 7 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 23h 55m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 14h 44m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 48m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 49m · restarts 2 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 1h 48m · restarts 2 · CPU 0.0% · mem 248 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 4h 10m · restarts 0 · CPU 0.5% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 9c930d5 (code a1c9cc5) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-19 16:20 UTC (0m ago) · HEAD last moved 10-19 16:05 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer a1c9cc5 · dashboard a1c9cc5 · lab-api a1c9cc5 · lab-sync a1c9cc5 · research a1c9cc5 · trader a21d698 · main's code a1c9cc5

## Cron
- lab_ops: last 10-19 16:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 16:20 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-19 16:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 16:20 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader f568bf3b5a2a · Lab f568bf3b5a2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 16:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T16:21:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"a1c9cc5","commit":"9c930d5","head_moved":"2026-10-19T16:05:58+00:00","last_fetch":"2026-10-19T16:20:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a1c9cc5","dashboard":"a1c9cc5","lab-api":"a1c9cc5","lab-sync":"a1c9cc5","research":"a1c9cc5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":72.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":6319},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":86138},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.9,"restarts":7,"service":"dashboard","state":"running","uptime_s":6533},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.5,"restarts":0,"service":"db","state":"running","uptime_s":86138},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.7,"restarts":10,"service":"harvester","state":"running","uptime_s":53079},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":6496},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":6550},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":248.4,"restarts":2,"service":"research","state":"running","uptime_s":6526},{"commit":"a21d6984b525","cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":15026}],"cron":{"lab_ops":{"at":"2026-10-19T16:20:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T16:20:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-19T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T16:20:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f568bf3b5a2a","bundle_pending":null,"lab_bundle":"f568bf3b5a2a","last_ok":"2026-10-19T16:20:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
