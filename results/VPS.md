# VPS · 2026-10-18 15:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 31m · restarts 3 · CPU 0.0% · mem 71 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 7d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 31m · restarts 8 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 18h 59m · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (24%)
- **harvester** running · up 44m · restarts 17 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 31m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 31m · restarts 3 · CPU 0.0% · mem 104 MiB of 256 MiB (40%)
- **research** running · up 1h 31m · restarts 3 · CPU 0.0% · mem 237 MiB of 4608 MiB (5%)
- **trader** running (healthy) · up 5h 40m · restarts 0 · CPU 0.5% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 963f5db (code 1eb621b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-18 15:46 UTC (0m ago) · HEAD last moved 10-18 15:34 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 1eb621b · dashboard 1eb621b · lab-api 1eb621b · lab-sync 1eb621b · research 1eb621b · trader a21d698 · main's code 1eb621b

## Cron
- lab_ops: last 10-18 15:46 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 15:45 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-18 15:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 15:46 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 15:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`

```json vps-facts
{"at":"2026-10-18T15:47:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"1eb621b","commit":"963f5db","head_moved":"2026-10-18T15:34:13+00:00","last_fetch":"2026-10-18T15:46:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1eb621b","dashboard":"1eb621b","lab-api":"1eb621b","lab-sync":"1eb621b","research":"1eb621b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":71.3,"restarts":3,"service":"analyzer","state":"running","uptime_s":5473},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":678552},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.8,"restarts":8,"service":"dashboard","state":"running","uptime_s":5512},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":30.6,"restarts":0,"service":"db","state":"running","uptime_s":68346},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":17,"service":"harvester","state":"running","uptime_s":2663},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":5494},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.5,"restarts":3,"service":"lab-sync","state":"running","uptime_s":5515},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":237.2,"restarts":3,"service":"research","state":"running","uptime_s":5508},{"commit":"a21d6984b525","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.5,"restarts":0,"service":"trader","state":"running","uptime_s":20455}],"cron":{"lab_ops":{"at":"2026-10-18T15:46:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T15:45:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-18T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T15:46:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T15:46:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
