# VPS · 2026-10-19 00:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 45m · restarts 1 · CPU 0.0% · mem 79 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 7h 46m · restarts 0 · CPU 2.9% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 46m · restarts 1 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 7h 46m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 37m · restarts 8 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 47m · restarts 1 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 47m · restarts 1 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 43m · restarts 1 · CPU 102.3% · mem 582 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 7h 46m · restarts 0 · CPU 0.3% · mem 215 MiB of 512 MiB (42%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 9e541b7 (code 8ea7925) · behind main 0 (as of the last fetch) · 26 changed tracked file(s)
- last fetch 10-19 00:11 UTC (0m ago) · HEAD last moved 10-18 23:58 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8ea7925 · dashboard 8ea7925 · lab-api 8ea7925 · lab-sync 8ea7925 · research 8ea7925 · trader a21d698 · main's code 8ea7925

## Cron
- lab_ops: last 10-19 00:11 UTC (0m ago), exit 0, 0.7 s
- lab_watchdog: last 10-19 00:10 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-19 00:07 UTC (4m ago), exit 0, 2.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 00:11 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader d55b71fc099a · Lab d55b71fc099a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 00:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T00:12:01+00:00","checkout":{"behind":0,"branch":"main","changed":26,"code_commit":"8ea7925","commit":"9e541b7","head_moved":"2026-10-18T23:58:25+00:00","last_fetch":"2026-10-19T00:11:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8ea7925","dashboard":"8ea7925","lab-api":"8ea7925","lab-sync":"8ea7925","research":"8ea7925","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":79.4,"restarts":1,"service":"analyzer","state":"running","uptime_s":6301},{"commit":null,"cpu_pct":2.93,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":27998},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":1,"service":"dashboard","state":"running","uptime_s":6387},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.2,"restarts":0,"service":"db","state":"running","uptime_s":27998},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":8,"service":"harvester","state":"running","uptime_s":2229},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":6445},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.0,"restarts":1,"service":"lab-sync","state":"running","uptime_s":6444},{"commit":null,"cpu_pct":102.34,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":581.7,"restarts":1,"service":"research","state":"running","uptime_s":6205},{"commit":"a21d6984b525","cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.6,"restarts":0,"service":"trader","state":"running","uptime_s":27998}],"cron":{"lab_ops":{"at":"2026-10-19T00:11:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-19T00:10:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-19T00:07:04+00:00","exit":0,"seconds":2.3}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T00:11:23+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d55b71fc099a","bundle_pending":null,"lab_bundle":"d55b71fc099a","last_ok":"2026-10-19T00:11:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
