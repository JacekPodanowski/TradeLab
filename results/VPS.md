# VPS · 2026-10-22 07:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 35m · restarts 9 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 3d 15h · restarts 0 · CPU 5.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 37m · restarts 22 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 3d 15h · restarts 0 · CPU 5.1% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 47m · restarts 9 · CPU 1.7% · mem 392 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 5h 37m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 37m · restarts 10 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 5h 36m · restarts 10 · CPU 0.1% · mem 453 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 1d 18h · restarts 0 · CPU 1.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 7c18889 (code 1181716) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 07:50 UTC (0m ago) · HEAD last moved 10-22 07:44 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 07:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 07:50 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-22 07:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 07:50 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 07:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T07:51:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1181716","commit":"7c18889","head_moved":"2026-10-22T07:44:36+00:00","last_fetch":"2026-10-22T07:50:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.9,"restarts":9,"service":"analyzer","state":"running","uptime_s":20115},{"commit":null,"cpu_pct":5.02,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":314740},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.1,"restarts":22,"service":"dashboard","state":"running","uptime_s":20232},{"commit":null,"cpu_pct":5.09,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.4,"restarts":0,"service":"db","state":"running","uptime_s":314740},{"commit":null,"cpu_pct":1.74,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":391.7,"restarts":9,"service":"harvester","state":"running","uptime_s":2873},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":20244},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":20254},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":452.8,"restarts":10,"service":"research","state":"running","uptime_s":20203},{"commit":"a21d6984b525","cpu_pct":1.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.7,"restarts":0,"service":"trader","state":"running","uptime_s":151524}],"cron":{"lab_ops":{"at":"2026-10-22T07:50:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T07:50:05+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-22T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T07:50:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T07:50:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
