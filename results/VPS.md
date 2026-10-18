# VPS · 2026-10-18 23:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 23m · restarts 1 · CPU 0.0% · mem 79 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 7h 24m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 24m · restarts 1 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 7h 24m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 15m · restarts 8 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 25m · restarts 1 · CPU 0.2% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 25m · restarts 1 · CPU 58.1% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 1h 21m · restarts 1 · CPU 0.0% · mem 384 MiB of 4608 MiB (8%)
- **trader** running (healthy) · up 7h 24m · restarts 0 · CPU 60.9% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 4906ff4 (code 8ea7925) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-18 23:50 UTC (-1m ago) · HEAD last moved 10-18 23:42 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8ea7925 · dashboard 8ea7925 · lab-api 8ea7925 · lab-sync 8ea7925 · research 8ea7925 · trader a21d698 · main's code 8ea7925

## Cron
- lab_ops: last 10-18 23:49 UTC (1m ago), exit 0, 0.8 s
- lab_watchdog: last 10-18 23:50 UTC (-1m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-18 23:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 23:50 UTC (-1m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 23:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-18T23:50:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8ea7925","commit":"4906ff4","head_moved":"2026-10-18T23:42:48+00:00","last_fetch":"2026-10-18T23:50:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8ea7925","dashboard":"8ea7925","lab-api":"8ea7925","lab-sync":"8ea7925","research":"8ea7925","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":79.4,"restarts":1,"service":"analyzer","state":"running","uptime_s":4982},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":26678},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":1,"service":"dashboard","state":"running","uptime_s":5067},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.2,"restarts":0,"service":"db","state":"running","uptime_s":26678},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":8,"service":"harvester","state":"running","uptime_s":909},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":1,"service":"lab-api","state":"running","uptime_s":5126},{"commit":null,"cpu_pct":58.13,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.2,"restarts":1,"service":"lab-sync","state":"running","uptime_s":5124},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":383.5,"restarts":1,"service":"research","state":"running","uptime_s":4885},{"commit":"a21d6984b525","cpu_pct":60.85,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.2,"restarts":0,"service":"trader","state":"running","uptime_s":26678}],"cron":{"lab_ops":{"at":"2026-10-18T23:49:02+00:00","exit":0,"seconds":0.8},"lab_watchdog":{"at":"2026-10-18T23:50:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-18T23:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T23:49:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T23:50:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
