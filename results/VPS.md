# VPS · 2026-10-18 11:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 49m · restarts 2 · CPU 0.0% · mem 48 MiB of 2304 MiB (2%)
- **autoheal** running (healthy) · up 7d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 52m · restarts 7 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 14h 33m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (23%)
- **harvester** running · up 22m · restarts 13 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 51m · restarts 2 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 52m · restarts 2 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 50m · restarts 2 · CPU 85.1% · mem 1640 MiB of 4608 MiB (36%)
- **trader** running (healthy) · up 1h 14m · restarts 0 · CPU 0.5% · mem 173 MiB of 512 MiB (34%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 5591dab (code d4aa4f0) · behind main 1 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 11:20 UTC (0m ago) · HEAD last moved 10-18 11:16 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer d4aa4f0 · dashboard d4aa4f0 · lab-api d4aa4f0 · lab-sync d4aa4f0 · research d4aa4f0 · trader a21d698 · main's code d4aa4f0

## Cron
- lab_ops: last 10-18 11:20 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 11:20 UTC (0m ago), exit 0, 4.7 s
- trader_autodeploy: last 10-18 11:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 11:20 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 43 task(s), about 0.0 h · status 10-18 11:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 10:04:09 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512`

```json vps-facts
{"at":"2026-10-18T11:21:02+00:00","checkout":{"behind":1,"branch":"main","changed":1,"code_commit":"d4aa4f0","commit":"5591dab","head_moved":"2026-10-18T11:16:07+00:00","last_fetch":"2026-10-18T11:20:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d4aa4f0","dashboard":"d4aa4f0","lab-api":"d4aa4f0","lab-sync":"d4aa4f0","research":"d4aa4f0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":2304,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":2989},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":662592},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":7,"service":"dashboard","state":"running","uptime_s":3127},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.5,"restarts":0,"service":"db","state":"running","uptime_s":52385},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":13,"service":"harvester","state":"running","uptime_s":1357},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":3104},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":3140},{"commit":null,"cpu_pct":85.09,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1640.4,"restarts":2,"service":"research","state":"running","uptime_s":3030},{"commit":"a21d6984b525","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":173.4,"restarts":0,"service":"trader","state":"running","uptime_s":4494}],"cron":{"lab_ops":{"at":"2026-10-18T11:20:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T11:20:06+00:00","exit":0,"seconds":4.7},"trader_autodeploy":{"at":"2026-10-18T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 10:04:09","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":43,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T11:20:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T11:20:24+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
