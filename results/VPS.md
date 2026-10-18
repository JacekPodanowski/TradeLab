# VPS · 2026-10-18 13:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 12m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 7d 18h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3h 15m · restarts 7 · CPU 25.7% · mem 90 MiB of 256 MiB (35%)
- **db** running (healthy) · up 16h 56m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (24%)
- **harvester** running · up 44m · restarts 15 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 3h 14m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 15m · restarts 2 · CPU 0.0% · mem 106 MiB of 256 MiB (42%)
- **research** running · up 3h 13m · restarts 2 · CPU 0.0% · mem 509 MiB of 4608 MiB (11%)
- **trader** running (healthy) · up 3h 37m · restarts 0 · CPU 0.6% · mem 186 MiB of 512 MiB (36%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ a536665 (code d4aa4f0) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 13:43 UTC (0m ago) · HEAD last moved 10-18 13:38 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer d4aa4f0 · dashboard d4aa4f0 · lab-api d4aa4f0 · lab-sync d4aa4f0 · research d4aa4f0 · trader a21d698 · main's code d4aa4f0

## Cron
- lab_ops: last 10-18 13:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 13:40 UTC (3m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-18 13:07 UTC (36m ago), exit 0, 4.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 13:43 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 13:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`

```json vps-facts
{"at":"2026-10-18T13:44:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"d4aa4f0","commit":"a536665","head_moved":"2026-10-18T13:38:19+00:00","last_fetch":"2026-10-18T13:43:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d4aa4f0","dashboard":"d4aa4f0","lab-api":"d4aa4f0","lab-sync":"d4aa4f0","research":"d4aa4f0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.4,"restarts":2,"service":"analyzer","state":"running","uptime_s":11570},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":671172},{"commit":null,"cpu_pct":25.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":90.2,"restarts":7,"service":"dashboard","state":"running","uptime_s":11708},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":30.3,"restarts":0,"service":"db","state":"running","uptime_s":60966},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":15,"service":"harvester","state":"running","uptime_s":2644},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":11685},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":11721},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":509.3,"restarts":2,"service":"research","state":"running","uptime_s":11611},{"commit":"a21d6984b525","cpu_pct":0.55,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":185.7,"restarts":0,"service":"trader","state":"running","uptime_s":13075}],"cron":{"lab_ops":{"at":"2026-10-18T13:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T13:40:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-18T13:07:05+00:00","exit":0,"seconds":4.1}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T13:44:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T13:43:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
