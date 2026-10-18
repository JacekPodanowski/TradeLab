# VPS · 2026-10-18 11:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 29m · restarts 2 · CPU 0.0% · mem 48 MiB of 2304 MiB (2%)
- **autoheal** running (healthy) · up 7d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 32m · restarts 7 · CPU 0.4% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 14h 13m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (23%)
- **harvester** running · up 2m · restarts 13 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 31m · restarts 2 · CPU 0.8% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 32m · restarts 2 · CPU 0.1% · mem 86 MiB of 256 MiB (34%)
- **research** running · up 30m · restarts 2 · CPU 102.4% · mem 1789 MiB of 4608 MiB (39%)
- **trader** running (healthy) · up 54m · restarts 0 · CPU 23.7% · mem 129 MiB of 512 MiB (25%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 167a693 (code d4aa4f0) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 11:00 UTC (0m ago) · HEAD last moved 10-18 11:00 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer d4aa4f0 · dashboard d4aa4f0 · lab-api d4aa4f0 · lab-sync d4aa4f0 · research d4aa4f0 · trader a21d698 · main's code d4aa4f0

## Cron
- lab_ops: last 10-18 11:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 11:00 UTC (1m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-18 10:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 11:00 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 179 task(s), about 0.1 h · status 10-18 11:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 10:04:09 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512`

```json vps-facts
{"at":"2026-10-18T11:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"d4aa4f0","commit":"167a693","head_moved":"2026-10-18T11:00:19+00:00","last_fetch":"2026-10-18T11:00:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d4aa4f0","dashboard":"d4aa4f0","lab-api":"d4aa4f0","lab-sync":"d4aa4f0","research":"d4aa4f0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":2304,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":1790},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":661393},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":7,"service":"dashboard","state":"running","uptime_s":1928},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.6,"restarts":0,"service":"db","state":"running","uptime_s":51187},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":13,"service":"harvester","state":"running","uptime_s":158},{"commit":null,"cpu_pct":0.83,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":1906},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":86.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":1942},{"commit":null,"cpu_pct":102.36,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1788.9,"restarts":2,"service":"research","state":"running","uptime_s":1832},{"commit":"a21d6984b525","cpu_pct":23.73,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":128.8,"restarts":0,"service":"trader","state":"running","uptime_s":3296}],"cron":{"lab_ops":{"at":"2026-10-18T11:00:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T11:00:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-18T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 10:04:09","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":179,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T11:00:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T11:00:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
