# VPS · 2026-10-15 04:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 97 · CPU 105.1% · mem 85 MiB of 768 MiB (11%)
- **autoheal** running (healthy) · up 4d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 6h 5m · restarts 0 · CPU 0.0% · mem 5 MiB of 1024 MiB (0%)
- **lab-api** running (healthy) · up 2h 57m · restarts 30 · CPU 0.2% · mem 15 MiB of 256 MiB (6%)
- **lab-sync** running · up 2h 58m · restarts 36 · CPU 0.0% · mem 97 MiB of 256 MiB (38%)
- **research** running · up 2h 58m · restarts 37 · CPU 268.5% · mem 1435 MiB of 5632 MiB (25%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 37.7% · mem 99 MiB of 256 MiB (39%)

## Disk
- data/: 5.41 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 56c9885 (code 41611ef) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-15 04:28 UTC (0m ago) · HEAD last moved 10-15 04:23 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 04:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 04:25 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-15 04:07 UTC (22m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 04:28 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 11 task(s), about 0.0 h · status 10-15 04:29 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T04:29:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"41611ef","commit":"56c9885","head_moved":"2026-10-15T04:23:39+00:00","last_fetch":"2026-10-15T04:28:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":105.13,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":85.0,"restarts":97,"service":"analyzer","state":"running","uptime_s":5},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":378673},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.8,"restarts":0,"service":"db","state":"running","uptime_s":292660},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":4.6,"restarts":0,"service":"harvester","state":"running","uptime_s":21951},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.2,"restarts":30,"service":"lab-api","state":"running","uptime_s":10674},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.8,"restarts":36,"service":"lab-sync","state":"running","uptime_s":10728},{"commit":null,"cpu_pct":268.49,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1434.6,"restarts":37,"service":"research","state":"running","uptime_s":10680},{"commit":"a21d6984b525","cpu_pct":37.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":98.9,"restarts":0,"service":"trader","state":"running","uptime_s":91241}],"cron":{"lab_ops":{"at":"2026-10-15T04:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T04:25:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-15T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.41,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":11,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T04:29:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T04:28:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
