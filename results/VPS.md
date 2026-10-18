# VPS · 2026-10-18 17:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 44m · restarts 0 · CPU 0.0% · mem 59 MiB of 1984 MiB (3%)
- **autoheal** running (healthy) · up 44m · restarts 0 · CPU 2.9% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 44m · restarts 0 · CPU 0.2% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 44m · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 43m · restarts 1 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 44m · restarts 0 · CPU 0.3% · mem 73 MiB of 256 MiB (29%)
- **lab-sync** running · up 44m · restarts 0 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 44m · restarts 0 · CPU 12.0% · mem 219 MiB of 4608 MiB (5%)
- **trader** running (healthy) · up 44m · restarts 0 · CPU 37.0% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 7a1cc70 (code 1eb621b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-18 17:09 UTC (0m ago) · HEAD last moved 10-18 16:56 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 1eb621b · dashboard 1eb621b · lab-api 1eb621b · lab-sync 1eb621b · research 1eb621b · trader a21d698 · main's code 1eb621b

## Cron
- lab_ops: last 10-18 17:09 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 17:10 UTC (0m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-18 17:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 17:09 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 17:10 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-18T17:10:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"1eb621b","commit":"7a1cc70","head_moved":"2026-10-18T16:56:37+00:00","last_fetch":"2026-10-18T17:09:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1eb621b","dashboard":"1eb621b","lab-api":"1eb621b","lab-sync":"1eb621b","research":"1eb621b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":59.1,"restarts":0,"service":"analyzer","state":"running","uptime_s":2678},{"commit":null,"cpu_pct":2.9,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":2678},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.7,"restarts":0,"service":"dashboard","state":"running","uptime_s":2678},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.1,"restarts":0,"service":"db","state":"running","uptime_s":2678},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.5,"restarts":1,"service":"harvester","state":"running","uptime_s":2611},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.2,"restarts":0,"service":"lab-api","state":"running","uptime_s":2678},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":2678},{"commit":null,"cpu_pct":12.0,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":219.2,"restarts":0,"service":"research","state":"running","uptime_s":2678},{"commit":"a21d6984b525","cpu_pct":36.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.6,"restarts":0,"service":"trader","state":"running","uptime_s":2678}],"cron":{"lab_ops":{"at":"2026-10-18T17:09:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T17:10:01+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-18T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T17:10:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T17:09:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
