# VPS · 2026-10-19 08:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 51m · restarts 4 · CPU 0.0% · mem 71 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 15h 46m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 54m · restarts 4 · CPU 0.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 15h 46m · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 6h 35m · restarts 10 · CPU 0.0% · mem 114 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 54m · restarts 4 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 4 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 53m · restarts 4 · CPU 101.5% · mem 1846 MiB of 4608 MiB (40%)
- **trader** running (healthy) · up 15h 46m · restarts 0 · CPU 0.4% · mem 230 MiB of 512 MiB (45%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.9 of 95.8 GB used

## Checkout
- main @ de67c8a (code d003c00) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 08:11 UTC (0m ago) · HEAD last moved 10-19 08:04 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer d003c00 · dashboard d003c00 · lab-api d003c00 · lab-sync d003c00 · research d003c00 · trader a21d698 · main's code d003c00

## Cron
- lab_ops: last 10-19 08:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 08:10 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-19 08:07 UTC (4m ago), exit 0, 3.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 08:11 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 9bcb27ee2071 · Lab 9bcb27ee2071 · the same

## Research
- ON (default: default on) · queue 253 task(s), about 0.2 h · status 10-19 08:11 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T08:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"d003c00","commit":"de67c8a","head_moved":"2026-10-19T08:04:36+00:00","last_fetch":"2026-10-19T08:11:54+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d003c00","dashboard":"d003c00","lab-api":"d003c00","lab-sync":"d003c00","research":"d003c00","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":71.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":3076},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":56799},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":4,"service":"dashboard","state":"running","uptime_s":3251},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.9,"restarts":0,"service":"db","state":"running","uptime_s":56799},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.5,"restarts":10,"service":"harvester","state":"running","uptime_s":23740},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":3247},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.0,"restarts":4,"service":"lab-sync","state":"running","uptime_s":3285},{"commit":null,"cpu_pct":101.53,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1846.3,"restarts":4,"service":"research","state":"running","uptime_s":3219},{"commit":"a21d6984b525","cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":229.5,"restarts":0,"service":"trader","state":"running","uptime_s":56799}],"cron":{"lab_ops":{"at":"2026-10-19T08:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T08:10:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-19T08:07:05+00:00","exit":0,"seconds":3.1}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.9},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":253,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T08:11:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9bcb27ee2071","bundle_pending":null,"lab_bundle":"9bcb27ee2071","last_ok":"2026-10-19T08:11:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
