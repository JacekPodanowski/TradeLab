# VPS · 2026-10-15 04:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2m · restarts 101 · CPU 31.2% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 6h 27m · restarts 0 · CPU 0.0% · mem 5 MiB of 1024 MiB (0%)
- **lab-api** running (healthy) · up 3h 19m · restarts 30 · CPU 0.3% · mem 15 MiB of 256 MiB (6%)
- **lab-sync** running · up 3h 20m · restarts 36 · CPU 0.0% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 3h 19m · restarts 37 · CPU 107.4% · mem 2368 MiB of 5632 MiB (42%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 11.3% · mem 110 MiB of 256 MiB (43%)

## Disk
- data/: 5.46 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 07ee6d3 (code 41611ef) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-15 04:51 UTC (0m ago) · HEAD last moved 10-15 04:39 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 04:50 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-15 04:50 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-15 04:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 04:50 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-15 04:51 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T04:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"41611ef","commit":"07ee6d3","head_moved":"2026-10-15T04:39:29+00:00","last_fetch":"2026-10-15T04:51:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":31.24,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.9,"restarts":101,"service":"analyzer","state":"running","uptime_s":126},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":379992},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.8,"restarts":0,"service":"db","state":"running","uptime_s":293979},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":4.7,"restarts":0,"service":"harvester","state":"running","uptime_s":23270},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.3,"restarts":30,"service":"lab-api","state":"running","uptime_s":11993},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.1,"restarts":36,"service":"lab-sync","state":"running","uptime_s":12047},{"commit":null,"cpu_pct":107.4,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2367.5,"restarts":37,"service":"research","state":"running","uptime_s":11999},{"commit":"a21d6984b525","cpu_pct":11.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":109.6,"restarts":0,"service":"trader","state":"running","uptime_s":92561}],"cron":{"lab_ops":{"at":"2026-10-15T04:50:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-15T04:50:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-15T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.46,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T04:51:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T04:50:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
