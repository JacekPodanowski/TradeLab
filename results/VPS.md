# VPS · 2026-10-18 14:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 34m · restarts 3 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 7d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 34m · restarts 8 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 18h 2m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (23%)
- **harvester** running · up 48m · restarts 16 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 34m · restarts 3 · CPU 0.9% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 34m · restarts 3 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 34m · restarts 3 · CPU 0.0% · mem 201 MiB of 4608 MiB (4%)
- **trader** running (healthy) · up 4h 43m · restarts 0 · CPU 34.4% · mem 185 MiB of 512 MiB (36%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 2bead8e (code 1eb621b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-18 14:50 UTC (-1m ago) · HEAD last moved 10-18 14:46 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 1eb621b · dashboard 1eb621b · lab-api 1eb621b · lab-sync 1eb621b · research 1eb621b · trader a21d698 · main's code 1eb621b

## Cron
- lab_ops: last 10-18 14:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 14:50 UTC (-1m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-18 14:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 14:50 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 14:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`

```json vps-facts
{"at":"2026-10-18T14:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1eb621b","commit":"2bead8e","head_moved":"2026-10-18T14:46:53+00:00","last_fetch":"2026-10-18T14:50:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1eb621b","dashboard":"1eb621b","lab-api":"1eb621b","lab-sync":"1eb621b","research":"1eb621b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":2053},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":675133},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":8,"service":"dashboard","state":"running","uptime_s":2093},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.9,"restarts":0,"service":"db","state":"running","uptime_s":64926},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":16,"service":"harvester","state":"running","uptime_s":2921},{"commit":null,"cpu_pct":0.93,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":2074},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":2096},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":201.4,"restarts":3,"service":"research","state":"running","uptime_s":2089},{"commit":"a21d6984b525","cpu_pct":34.39,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":185.2,"restarts":0,"service":"trader","state":"running","uptime_s":17036}],"cron":{"lab_ops":{"at":"2026-10-18T14:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T14:50:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-18T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T14:49:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T14:50:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
