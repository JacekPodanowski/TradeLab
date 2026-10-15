# VPS · 2026-10-15 10:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 231 · CPU 93.1% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 15h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 15h · restarts 0 · CPU 0.0% · mem 29 MiB of 320 MiB (9%)
- **harvester** running · up 11h 57m · restarts 0 · CPU 0.0% · mem 6 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 8h 49m · restarts 30 · CPU 0.6% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 8h 50m · restarts 36 · CPU 0.0% · mem 96 MiB of 256 MiB (37%)
- **research** running · up 8h 49m · restarts 37 · CPU 0.0% · mem 372 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 5.7% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 7b369bf (code 41611ef) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-15 10:21 UTC (0m ago) · HEAD last moved 10-15 10:11 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 10:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 10:20 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-15 10:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 10:20 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 10:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T10:21:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"41611ef","commit":"7b369bf","head_moved":"2026-10-15T10:11:36+00:00","last_fetch":"2026-10-15T10:21:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":93.13,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.8,"restarts":231,"service":"analyzer","state":"running","uptime_s":95},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":399790},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.1,"restarts":0,"service":"db","state":"running","uptime_s":313777},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":6.3,"restarts":0,"service":"harvester","state":"running","uptime_s":43068},{"commit":null,"cpu_pct":0.63,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.2,"restarts":30,"service":"lab-api","state":"running","uptime_s":31791},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":95.5,"restarts":36,"service":"lab-sync","state":"running","uptime_s":31845},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":372.4,"restarts":37,"service":"research","state":"running","uptime_s":31797},{"commit":"a21d6984b525","cpu_pct":5.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.1,"restarts":0,"service":"trader","state":"running","uptime_s":112359}],"cron":{"lab_ops":{"at":"2026-10-15T10:20:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T10:20:01+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-15T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T10:20:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T10:20:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
