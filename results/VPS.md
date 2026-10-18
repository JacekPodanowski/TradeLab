# VPS · 2026-10-18 18:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 39m · restarts 0 · CPU 0.0% · mem 55 MiB of 1984 MiB (3%)
- **autoheal** running (healthy) · up 1h 39m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 39m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 1h 39m · restarts 0 · CPU 0.6% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 37m · restarts 2 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 39m · restarts 0 · CPU 0.2% · mem 71 MiB of 256 MiB (28%)
- **lab-sync** running · up 1h 39m · restarts 0 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 1h 39m · restarts 0 · CPU 0.0% · mem 238 MiB of 4608 MiB (5%)
- **trader** running (healthy) · up 1h 39m · restarts 0 · CPU 25.0% · mem 189 MiB of 512 MiB (37%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ a4d2be3 (code 1eb621b) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 18:04 UTC (0m ago) · HEAD last moved 10-18 17:58 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 1eb621b · dashboard 1eb621b · lab-api 1eb621b · lab-sync 1eb621b · research 1eb621b · trader a21d698 · main's code 1eb621b

## Cron
- lab_ops: last 10-18 18:04 UTC (0m ago), exit 0, 0.7 s
- lab_watchdog: last 10-18 18:05 UTC (-1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-18 17:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 18:04 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 18:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-18T18:05:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"1eb621b","commit":"a4d2be3","head_moved":"2026-10-18T17:58:59+00:00","last_fetch":"2026-10-18T18:04:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1eb621b","dashboard":"1eb621b","lab-api":"1eb621b","lab-sync":"1eb621b","research":"1eb621b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":54.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":5978},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":5978},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.5,"restarts":0,"service":"dashboard","state":"running","uptime_s":5978},{"commit":null,"cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.9,"restarts":0,"service":"db","state":"running","uptime_s":5978},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":2,"service":"harvester","state":"running","uptime_s":2241},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":5978},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":5978},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":238.3,"restarts":0,"service":"research","state":"running","uptime_s":5978},{"commit":"a21d6984b525","cpu_pct":25.03,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":189.0,"restarts":0,"service":"trader","state":"running","uptime_s":5978}],"cron":{"lab_ops":{"at":"2026-10-18T18:04:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-18T18:05:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-18T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T18:04:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T18:04:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
