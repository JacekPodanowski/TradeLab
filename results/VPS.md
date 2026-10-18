# VPS · 2026-10-18 10:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 1 · CPU 0.0% · mem 48 MiB of 2304 MiB (2%)
- **autoheal** running (healthy) · up 7d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 6 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 13h 39m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (23%)
- **harvester** running · up 29m · restarts 12 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 9m · restarts 1 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 9m · restarts 1 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 8m · restarts 1 · CPU 99.1% · mem 761 MiB of 4608 MiB (17%)
- **trader** running (healthy) · up 20m · restarts 0 · CPU 0.2% · mem 122 MiB of 512 MiB (24%)

## Disk
- data/: 6.11 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 9f66521 (code aec063d) · behind main 4 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-18 10:26 UTC (0m ago) · HEAD last moved 10-18 10:25 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer aec063d · dashboard aec063d · lab-api aec063d · lab-sync aec063d · research aec063d · trader a21d698 · main's code aec063d

## Cron
- lab_ops: last 10-18 10:26 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-18 10:25 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-18 10:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 10:26 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader d7e775bf8f7b · Lab d7e775bf8f7b · the same

## Research
- ON (default: default on) · queue 72 task(s), about 0.0 h · status 10-18 10:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 10:04:09 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512`

```json vps-facts
{"at":"2026-10-18T10:27:02+00:00","checkout":{"behind":4,"branch":"main","changed":3,"code_commit":"aec063d","commit":"9f66521","head_moved":"2026-10-18T10:25:30+00:00","last_fetch":"2026-10-18T10:26:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"aec063d","dashboard":"aec063d","lab-api":"aec063d","lab-sync":"aec063d","research":"aec063d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":2304,"mem_mib":47.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":351},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":659351},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":6,"service":"dashboard","state":"running","uptime_s":549},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":29.4,"restarts":0,"service":"db","state":"running","uptime_s":49145},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":12,"service":"harvester","state":"running","uptime_s":1791},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.1,"restarts":1,"service":"lab-api","state":"running","uptime_s":589},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.9,"restarts":1,"service":"lab-sync","state":"running","uptime_s":544},{"commit":null,"cpu_pct":99.07,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":761.4,"restarts":1,"service":"research","state":"running","uptime_s":504},{"commit":"a21d6984b525","cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":121.8,"restarts":0,"service":"trader","state":"running","uptime_s":1254}],"cron":{"lab_ops":{"at":"2026-10-18T10:26:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-18T10:25:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-18T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.11,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 10:04:09","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":72,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T10:26:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d7e775bf8f7b","bundle_pending":null,"lab_bundle":"d7e775bf8f7b","last_ok":"2026-10-18T10:26:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
