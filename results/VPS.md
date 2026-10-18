# VPS · 2026-10-18 22:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 52m · restarts 0 · CPU 0.0% · mem 145 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 5h 52m · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 52m · restarts 0 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5h 52m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 45m · restarts 6 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 5h 52m · restarts 0 · CPU 0.2% · mem 72 MiB of 256 MiB (28%)
- **lab-sync** running · up 5h 52m · restarts 0 · CPU 0.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 5h 52m · restarts 0 · CPU 101.5% · mem 1310 MiB of 4608 MiB (28%)
- **trader** running (healthy) · up 5h 52m · restarts 0 · CPU 0.2% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ b52ae50 (code 1eb621b) · behind main 0 (as of the last fetch) · 25 changed tracked file(s)
- last fetch 10-18 22:17 UTC (0m ago) · HEAD last moved 10-18 22:17 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 1eb621b · dashboard 1eb621b · lab-api 1eb621b · lab-sync 1eb621b · research 1eb621b · trader a21d698 · main's code 1eb621b

## Cron
- lab_ops: last 10-18 22:17 UTC (0m ago), exit 0, 0.5 s
- lab_watchdog: last 10-18 22:15 UTC (2m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-18 22:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 22:17 UTC (1m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 104 task(s), about 0.0 h · status 10-18 22:16 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-18T22:18:01+00:00","checkout":{"behind":0,"branch":"main","changed":25,"code_commit":"1eb621b","commit":"b52ae50","head_moved":"2026-10-18T22:17:10+00:00","last_fetch":"2026-10-18T22:17:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1eb621b","dashboard":"1eb621b","lab-api":"1eb621b","lab-sync":"1eb621b","research":"1eb621b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":144.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":21158},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":21158},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":0,"service":"dashboard","state":"running","uptime_s":21158},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.3,"restarts":0,"service":"db","state":"running","uptime_s":21158},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":6,"service":"harvester","state":"running","uptime_s":2731},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":21158},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":120.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":21158},{"commit":null,"cpu_pct":101.49,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1309.7,"restarts":0,"service":"research","state":"running","uptime_s":21158},{"commit":"a21d6984b525","cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.0,"restarts":0,"service":"trader","state":"running","uptime_s":21158}],"cron":{"lab_ops":{"at":"2026-10-18T22:17:02+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-18T22:15:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-18T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":104,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T22:16:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T22:17:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
