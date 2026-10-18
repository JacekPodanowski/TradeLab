# VPS · 2026-10-18 11:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 11m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 7d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 1h 14m · restarts 7 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 14h 55m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (23%)
- **harvester** running · up 44m · restarts 13 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 13m · restarts 2 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 14m · restarts 2 · CPU 0.0% · mem 109 MiB of 256 MiB (43%)
- **research** running · up 1h 12m · restarts 2 · CPU 101.2% · mem 2767 MiB of 4608 MiB (60%)
- **trader** running (healthy) · up 1h 36m · restarts 0 · CPU 0.3% · mem 150 MiB of 512 MiB (29%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ af5b7dd (code d4aa4f0) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-18 11:42 UTC (0m ago) · HEAD last moved 10-18 11:32 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer d4aa4f0 · dashboard d4aa4f0 · lab-api d4aa4f0 · lab-sync d4aa4f0 · research d4aa4f0 · trader a21d698 · main's code d4aa4f0

## Cron
- lab_ops: last 10-18 11:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 11:40 UTC (2m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-18 11:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 11:42 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 1 task(s) · status 10-18 11:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 10:04:09 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512`

```json vps-facts
{"at":"2026-10-18T11:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"d4aa4f0","commit":"af5b7dd","head_moved":"2026-10-18T11:32:02+00:00","last_fetch":"2026-10-18T11:42:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d4aa4f0","dashboard":"d4aa4f0","lab-api":"d4aa4f0","lab-sync":"d4aa4f0","research":"d4aa4f0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":4309},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":663912},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":7,"service":"dashboard","state":"running","uptime_s":4447},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.9,"restarts":0,"service":"db","state":"running","uptime_s":53706},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":13,"service":"harvester","state":"running","uptime_s":2677},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":4425},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":4461},{"commit":null,"cpu_pct":101.16,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2766.8,"restarts":2,"service":"research","state":"running","uptime_s":4351},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":149.8,"restarts":0,"service":"trader","state":"running","uptime_s":5815}],"cron":{"lab_ops":{"at":"2026-10-18T11:42:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T11:40:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-18T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 10:04:09","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":null,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T11:42:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T11:42:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
