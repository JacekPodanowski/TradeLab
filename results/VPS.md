# VPS · 2026-10-18 10:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 2 · CPU 0.0% · mem 48 MiB of 2304 MiB (2%)
- **autoheal** running (healthy) · up 7d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 7 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 14h 2m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (23%)
- **harvester** running · up 52m · restarts 12 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 20m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 2 · CPU 0.1% · mem 86 MiB of 256 MiB (34%)
- **research** running · up 19m · restarts 2 · CPU 109.3% · mem 1233 MiB of 4608 MiB (27%)
- **trader** running (healthy) · up 43m · restarts 0 · CPU 34.3% · mem 118 MiB of 512 MiB (23%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 93699e2 (code d4aa4f0) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-18 10:49 UTC (0m ago) · HEAD last moved 10-18 10:44 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer d4aa4f0 · dashboard d4aa4f0 · lab-api d4aa4f0 · lab-sync d4aa4f0 · research d4aa4f0 · trader a21d698 · main's code d4aa4f0

## Cron
- lab_ops: last 10-18 10:49 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 10:50 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-18 10:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 10:49 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 255 task(s), about 0.2 h · status 10-18 10:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 10:04:09 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512`

```json vps-facts
{"at":"2026-10-18T10:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"d4aa4f0","commit":"93699e2","head_moved":"2026-10-18T10:44:33+00:00","last_fetch":"2026-10-18T10:49:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d4aa4f0","dashboard":"d4aa4f0","lab-api":"d4aa4f0","lab-sync":"d4aa4f0","research":"d4aa4f0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":2304,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":1130},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":660733},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":7,"service":"dashboard","state":"running","uptime_s":1268},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.6,"restarts":0,"service":"db","state":"running","uptime_s":50526},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":12,"service":"harvester","state":"running","uptime_s":3173},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":1246},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":86.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":1282},{"commit":null,"cpu_pct":109.35,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1232.9,"restarts":2,"service":"research","state":"running","uptime_s":1172},{"commit":"a21d6984b525","cpu_pct":34.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":118.3,"restarts":0,"service":"trader","state":"running","uptime_s":2636}],"cron":{"lab_ops":{"at":"2026-10-18T10:49:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T10:50:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-18T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 10:04:09","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":255,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T10:49:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T10:49:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
