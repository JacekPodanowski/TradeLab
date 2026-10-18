# VPS · 2026-10-18 18:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 12m · restarts 0 · CPU 0.0% · mem 55 MiB of 1984 MiB (3%)
- **autoheal** running (healthy) · up 2h 12m · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 12m · restarts 0 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2h 12m · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 9m · restarts 3 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 2h 12m · restarts 0 · CPU 0.2% · mem 71 MiB of 256 MiB (28%)
- **lab-sync** running · up 2h 12m · restarts 0 · CPU 0.0% · mem 109 MiB of 256 MiB (43%)
- **research** running · up 2h 12m · restarts 0 · CPU 0.0% · mem 257 MiB of 4608 MiB (6%)
- **trader** running (healthy) · up 2h 12m · restarts 0 · CPU 0.3% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 464659b (code 1eb621b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-18 18:37 UTC (0m ago) · HEAD last moved 10-18 18:30 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 1eb621b · dashboard 1eb621b · lab-api 1eb621b · lab-sync 1eb621b · research 1eb621b · trader a21d698 · main's code 1eb621b

## Cron
- lab_ops: last 10-18 18:37 UTC (0m ago), exit 0, 0.6 s
- lab_watchdog: last 10-18 18:35 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-18 18:07 UTC (30m ago), exit 0, 2.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 18:37 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 18:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-18T18:38:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1eb621b","commit":"464659b","head_moved":"2026-10-18T18:30:11+00:00","last_fetch":"2026-10-18T18:37:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1eb621b","dashboard":"1eb621b","lab-api":"1eb621b","lab-sync":"1eb621b","research":"1eb621b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":54.9,"restarts":0,"service":"analyzer","state":"running","uptime_s":7957},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":7957},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":0,"service":"dashboard","state":"running","uptime_s":7957},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":7957},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":3,"service":"harvester","state":"running","uptime_s":550},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.9,"restarts":0,"service":"lab-api","state":"running","uptime_s":7957},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":7957},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":257.2,"restarts":0,"service":"research","state":"running","uptime_s":7957},{"commit":"a21d6984b525","cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":190.6,"restarts":0,"service":"trader","state":"running","uptime_s":7957}],"cron":{"lab_ops":{"at":"2026-10-18T18:37:02+00:00","exit":0,"seconds":0.6},"lab_watchdog":{"at":"2026-10-18T18:35:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-18T18:07:04+00:00","exit":0,"seconds":2.3}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"},"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T18:37:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T18:37:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
