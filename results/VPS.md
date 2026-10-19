# VPS · 2026-10-19 05:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 4m · restarts 3 · CPU 0.0% · mem 72 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 12h 49m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 5m · restarts 3 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 12h 49m · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 3h 38m · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 3h 5m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 5m · restarts 3 · CPU 0.0% · mem 109 MiB of 256 MiB (42%)
- **research** running · up 3h 5m · restarts 3 · CPU 0.0% · mem 443 MiB of 4608 MiB (10%)
- **trader** running (healthy) · up 12h 49m · restarts 0 · CPU 0.3% · mem 229 MiB of 512 MiB (45%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.8 of 95.8 GB used

## Checkout
- main @ 73513fc (code 268d3a7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-19 05:15 UTC (-1m ago) · HEAD last moved 10-19 05:01 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 268d3a7 · dashboard 268d3a7 · lab-api 268d3a7 · lab-sync 268d3a7 · research 268d3a7 · trader a21d698 · main's code 268d3a7

## Cron
- lab_ops: last 10-19 05:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 05:15 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-19 05:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 05:15 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 14910630fc6c · Lab 14910630fc6c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 05:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T05:15:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"268d3a7","commit":"73513fc","head_moved":"2026-10-19T05:01:35+00:00","last_fetch":"2026-10-19T05:15:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"268d3a7","dashboard":"268d3a7","lab-api":"268d3a7","lab-sync":"268d3a7","research":"268d3a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":72.2,"restarts":3,"service":"analyzer","state":"running","uptime_s":11056},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":46180},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":3,"service":"dashboard","state":"running","uptime_s":11121},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.8,"restarts":0,"service":"db","state":"running","uptime_s":46180},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.4,"restarts":10,"service":"harvester","state":"running","uptime_s":13121},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":11117},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":11156},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":442.7,"restarts":3,"service":"research","state":"running","uptime_s":11117},{"commit":"a21d6984b525","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":229.2,"restarts":0,"service":"trader","state":"running","uptime_s":46180}],"cron":{"lab_ops":{"at":"2026-10-19T05:14:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T05:15:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-19T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T05:14:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"14910630fc6c","bundle_pending":null,"lab_bundle":"14910630fc6c","last_ok":"2026-10-19T05:15:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
