# VPS · 2026-10-20 02:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 5 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 20m · restarts 10 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 10h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 1h · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 20m · restarts 5 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 5 · CPU 0.0% · mem 88 MiB of 256 MiB (34%)
- **research** running · up 20m · restarts 5 · CPU 0.0% · mem 168 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 14h 30m · restarts 0 · CPU 0.3% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.1 of 95.8 GB used

## Checkout
- main @ 8c14dda (code de7b5ee) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 02:40 UTC (0m ago) · HEAD last moved 10-20 02:35 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer de7b5ee · dashboard de7b5ee · lab-api de7b5ee · lab-sync de7b5ee · research de7b5ee · trader a21d698 · main's code de7b5ee

## Cron
- lab_ops: last 10-20 02:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 02:40 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-20 02:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 02:40 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader ae746abe9d2a · Lab ae746abe9d2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 02:41 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T02:41:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"de7b5ee","commit":"8c14dda","head_moved":"2026-10-20T02:35:36+00:00","last_fetch":"2026-10-20T02:40:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"de7b5ee","dashboard":"de7b5ee","lab-api":"de7b5ee","lab-sync":"de7b5ee","research":"de7b5ee","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.9,"restarts":5,"service":"analyzer","state":"running","uptime_s":1212},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":123339},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":10,"service":"dashboard","state":"running","uptime_s":1227},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":123339},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.6,"restarts":10,"service":"harvester","state":"running","uptime_s":90280},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":5,"service":"lab-api","state":"running","uptime_s":1242},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":88.0,"restarts":5,"service":"lab-sync","state":"running","uptime_s":1276},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":168.2,"restarts":5,"service":"research","state":"running","uptime_s":1215},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.1,"restarts":0,"service":"trader","state":"running","uptime_s":52227}],"cron":{"lab_ops":{"at":"2026-10-20T02:40:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T02:40:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-20T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T02:41:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ae746abe9d2a","bundle_pending":null,"lab_bundle":"ae746abe9d2a","last_ok":"2026-10-20T02:40:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
