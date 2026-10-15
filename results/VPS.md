# VPS · 2026-10-15 06:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2m · restarts 138 · CPU 54.0% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 11h · restarts 0 · CPU 0.0% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 8h 28m · restarts 0 · CPU 0.0% · mem 6 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 5h 20m · restarts 30 · CPU 37.5% · mem 30 MiB of 256 MiB (12%)
- **lab-sync** running · up 5h 21m · restarts 36 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 5h 20m · restarts 37 · CPU 300.9% · mem 1624 MiB of 5632 MiB (29%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 2.1% · mem 102 MiB of 256 MiB (40%)

## Disk
- data/: 5.51 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ d4eade5 (code 41611ef) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-15 06:51 UTC (0m ago) · HEAD last moved 10-15 06:44 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 06:51 UTC (0m ago), exit 0, 0.3 s
- lab_watchdog: last 10-15 06:50 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-15 06:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 06:51 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 4 task(s), about 0.0 h · status 10-15 06:52 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T06:52:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"41611ef","commit":"d4eade5","head_moved":"2026-10-15T06:44:51+00:00","last_fetch":"2026-10-15T06:51:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":53.98,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":768.0,"restarts":138,"service":"analyzer","state":"running","uptime_s":137},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":387251},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.9,"restarts":0,"service":"db","state":"running","uptime_s":301238},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":6.2,"restarts":0,"service":"harvester","state":"running","uptime_s":30529},{"commit":null,"cpu_pct":37.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":29.6,"restarts":30,"service":"lab-api","state":"running","uptime_s":19252},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.0,"restarts":36,"service":"lab-sync","state":"running","uptime_s":19306},{"commit":null,"cpu_pct":300.85,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1624.1,"restarts":37,"service":"research","state":"running","uptime_s":19257},{"commit":"a21d6984b525","cpu_pct":2.1,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":101.5,"restarts":0,"service":"trader","state":"running","uptime_s":99819}],"cron":{"lab_ops":{"at":"2026-10-15T06:51:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-15T06:50:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-15T06:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.51,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":4,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T06:52:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T06:51:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
