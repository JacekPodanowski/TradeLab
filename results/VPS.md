# VPS · 2026-10-19 05:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 37m · restarts 3 · CPU 0.0% · mem 72 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 13h 22m · restarts 0 · CPU 4.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 38m · restarts 3 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 13h 22m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 4h 11m · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 3h 38m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 38m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 3h 38m · restarts 3 · CPU 0.0% · mem 453 MiB of 4608 MiB (10%)
- **trader** running (healthy) · up 13h 22m · restarts 0 · CPU 0.3% · mem 231 MiB of 512 MiB (45%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.8 of 95.8 GB used

## Checkout
- main @ 53634ba (code 268d3a7) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-19 05:47 UTC (0m ago) · HEAD last moved 10-19 05:32 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 268d3a7 · dashboard 268d3a7 · lab-api 268d3a7 · lab-sync 268d3a7 · research 268d3a7 · trader a21d698 · main's code 268d3a7

## Cron
- lab_ops: last 10-19 05:47 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-19 05:45 UTC (3m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-19 05:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 05:47 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 14910630fc6c · Lab 14910630fc6c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 05:46 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T05:48:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"268d3a7","commit":"53634ba","head_moved":"2026-10-19T05:32:50+00:00","last_fetch":"2026-10-19T05:47:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"268d3a7","dashboard":"268d3a7","lab-api":"268d3a7","lab-sync":"268d3a7","research":"268d3a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":72.1,"restarts":3,"service":"analyzer","state":"running","uptime_s":13035},{"commit":null,"cpu_pct":3.97,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":48159},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":3,"service":"dashboard","state":"running","uptime_s":13099},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.5,"restarts":0,"service":"db","state":"running","uptime_s":48159},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.4,"restarts":10,"service":"harvester","state":"running","uptime_s":15099},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":3,"service":"lab-api","state":"running","uptime_s":13095},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.6,"restarts":3,"service":"lab-sync","state":"running","uptime_s":13134},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":453.3,"restarts":3,"service":"research","state":"running","uptime_s":13096},{"commit":"a21d6984b525","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":231.2,"restarts":0,"service":"trader","state":"running","uptime_s":48159}],"cron":{"lab_ops":{"at":"2026-10-19T05:47:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-19T05:45:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-19T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.8},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T05:46:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"14910630fc6c","bundle_pending":null,"lab_bundle":"14910630fc6c","last_ok":"2026-10-19T05:47:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
