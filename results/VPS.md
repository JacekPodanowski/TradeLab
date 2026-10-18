# VPS · 2026-10-18 19:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 34m · restarts 0 · CPU 0.0% · mem 55 MiB of 1984 MiB (3%)
- **autoheal** running (healthy) · up 2h 34m · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 34m · restarts 0 · CPU 9.9% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 2h 34m · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 31m · restarts 3 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 34m · restarts 0 · CPU 44.4% · mem 82 MiB of 256 MiB (32%)
- **lab-sync** running · up 2h 34m · restarts 0 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 2h 34m · restarts 0 · CPU 113.0% · mem 521 MiB of 4608 MiB (11%)
- **trader** running (healthy) · up 2h 34m · restarts 0 · CPU 134.4% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ b7a4907 (code 1eb621b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-18 18:59 UTC (0m ago) · HEAD last moved 10-18 18:45 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 1eb621b · dashboard 1eb621b · lab-api 1eb621b · lab-sync 1eb621b · research 1eb621b · trader a21d698 · main's code 1eb621b

## Cron
- lab_ops: last 10-18 18:59 UTC (0m ago), exit 0, 0.7 s
- lab_watchdog: last 10-18 19:00 UTC (-1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-18 18:07 UTC (52m ago), exit 0, 2.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 18:59 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 18:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-18T19:00:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"1eb621b","commit":"b7a4907","head_moved":"2026-10-18T18:45:46+00:00","last_fetch":"2026-10-18T18:59:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1eb621b","dashboard":"1eb621b","lab-api":"1eb621b","lab-sync":"1eb621b","research":"1eb621b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":54.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":9278},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":9277},{"commit":null,"cpu_pct":9.91,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.0,"restarts":0,"service":"dashboard","state":"running","uptime_s":9278},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":9277},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":3,"service":"harvester","state":"running","uptime_s":1870},{"commit":null,"cpu_pct":44.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":82.2,"restarts":0,"service":"lab-api","state":"running","uptime_s":9278},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":9278},{"commit":null,"cpu_pct":113.01,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":520.7,"restarts":0,"service":"research","state":"running","uptime_s":9278},{"commit":"a21d6984b525","cpu_pct":134.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.6,"restarts":0,"service":"trader","state":"running","uptime_s":9277}],"cron":{"lab_ops":{"at":"2026-10-18T18:59:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-18T19:00:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-18T18:07:04+00:00","exit":0,"seconds":2.3}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T18:59:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T18:59:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
