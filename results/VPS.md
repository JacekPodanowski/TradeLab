# VPS · 2026-10-18 10:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 2 · CPU 0.0% · mem 48 MiB of 2304 MiB (2%)
- **autoheal** running (healthy) · up 7d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10m · restarts 7 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 13h 51m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (23%)
- **harvester** running · up 41m · restarts 12 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 9m · restarts 2 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 2 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 8m · restarts 2 · CPU 0.1% · mem 852 MiB of 4608 MiB (18%)
- **trader** running (healthy) · up 32m · restarts 0 · CPU 1.3% · mem 121 MiB of 512 MiB (24%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.4 of 95.8 GB used

## Checkout
- main @ 5fc3a8a (code d4aa4f0) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-18 10:38 UTC (0m ago) · HEAD last moved 10-18 10:34 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer d4aa4f0 · dashboard d4aa4f0 · lab-api d4aa4f0 · lab-sync d4aa4f0 · research d4aa4f0 · trader a21d698 · main's code d4aa4f0

## Cron
- lab_ops: last 10-18 10:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 10:35 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-18 10:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 10:38 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader d7e775bf8f7b · Lab d7e775bf8f7b · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 10:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 10:04:09 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512`

```json vps-facts
{"at":"2026-10-18T10:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"d4aa4f0","commit":"5fc3a8a","head_moved":"2026-10-18T10:34:06+00:00","last_fetch":"2026-10-18T10:38:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d4aa4f0","dashboard":"d4aa4f0","lab-api":"d4aa4f0","lab-sync":"d4aa4f0","research":"d4aa4f0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":2304,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":469},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":660072},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":7,"service":"dashboard","state":"running","uptime_s":607},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.5,"restarts":0,"service":"db","state":"running","uptime_s":49865},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":12,"service":"harvester","state":"running","uptime_s":2512},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":584},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":621},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":852.4,"restarts":2,"service":"research","state":"running","uptime_s":511},{"commit":"a21d6984b525","cpu_pct":1.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":121.4,"restarts":0,"service":"trader","state":"running","uptime_s":1975}],"cron":{"lab_ops":{"at":"2026-10-18T10:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T10:35:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-18T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.4},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 10:04:09","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T10:38:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d7e775bf8f7b","bundle_pending":null,"lab_bundle":"d7e775bf8f7b","last_ok":"2026-10-18T10:38:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
