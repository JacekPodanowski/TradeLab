# VPS · 2026-10-18 10:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 0 · CPU 0.0% · mem 48 MiB of 2304 MiB (2%)
- **autoheal** running (healthy) · up 7d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 10m · restarts 5 · CPU 0.3% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 13h 24m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (24%)
- **harvester** running · up 14m · restarts 12 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 5m · restarts 0 · CPU 0.4% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 5m · restarts 0 · CPU 0.0% · mem 74 MiB of 256 MiB (29%)
- **research** running · up 5m · restarts 0 · CPU 290.1% · mem 855 MiB of 4608 MiB (19%)
- **trader** running (healthy) · up 5m · restarts 0 · CPU 0.7% · mem 96 MiB of 512 MiB (19%)

## Disk
- data/: 6.11 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.1 of 95.8 GB used

## Checkout
- main @ 596db40 (code 2cbbdb1) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-18 10:11 UTC (0m ago) · HEAD last moved 10-18 10:06 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2cbbdb1 · dashboard 2cbbdb1 · lab-api 2cbbdb1 · lab-sync 2cbbdb1 · research 2cbbdb1 · trader a21d698 · main's code 2cbbdb1

## Cron
- lab_ops: last 10-18 10:11 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 10:10 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-18 10:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 10:11 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader d7e775bf8f7b · Lab d7e775bf8f7b · the same

## Research
- ON (default: default on) · queue 126 task(s), about 0.0 h · status 10-18 10:12 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 10:04:09 UTC (1×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512`

```json vps-facts
{"at":"2026-10-18T10:12:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2cbbdb1","commit":"596db40","head_moved":"2026-10-18T10:06:14+00:00","last_fetch":"2026-10-18T10:11:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2cbbdb1","dashboard":"2cbbdb1","lab-api":"2cbbdb1","lab-sync":"2cbbdb1","research":"2cbbdb1","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":2304,"mem_mib":47.5,"restarts":0,"service":"analyzer","state":"running","uptime_s":353},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":658450},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.2,"restarts":5,"service":"dashboard","state":"running","uptime_s":610},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":30.4,"restarts":0,"service":"db","state":"running","uptime_s":48244},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":12,"service":"harvester","state":"running","uptime_s":890},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":353},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":74.3,"restarts":0,"service":"lab-sync","state":"running","uptime_s":353},{"commit":null,"cpu_pct":290.11,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":855.1,"restarts":0,"service":"research","state":"running","uptime_s":353},{"commit":"a21d6984b525","cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":95.8,"restarts":0,"service":"trader","state":"running","uptime_s":353}],"cron":{"lab_ops":{"at":"2026-10-18T10:11:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T10:10:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-18T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.11,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.1},"errors":{"tradelab-dashboard":{"count":1,"last":"2026-10-18 10:04:09","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 138933852082512"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":126,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T10:12:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d7e775bf8f7b","bundle_pending":null,"lab_bundle":"d7e775bf8f7b","last_ok":"2026-10-18T10:11:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
