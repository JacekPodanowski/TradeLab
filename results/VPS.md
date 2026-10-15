# VPS · 2026-10-15 04:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3m · restarts 94 · CPU 12.1% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 8h · restarts 0 · CPU 0.0% · mem 5 MiB of 64 MiB (7%)
- **db** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 18 MiB of 320 MiB (6%)
- **harvester** running · up 5h 51m · restarts 0 · CPU 0.0% · mem 5 MiB of 1024 MiB (0%)
- **lab-api** running (healthy) · up 2h 43m · restarts 30 · CPU 19.4% · mem 13 MiB of 256 MiB (5%)
- **lab-sync** running · up 2h 44m · restarts 36 · CPU 0.0% · mem 89 MiB of 256 MiB (35%)
- **research** running · up 2h 43m · restarts 37 · CPU 603.2% · mem 2528 MiB of 5632 MiB (45%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.4% · mem 99 MiB of 256 MiB (39%)

## Disk
- data/: 5.41 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ dc6f94e (code 41611ef) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-15 04:15 UTC (0m ago) · HEAD last moved 10-15 04:07 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 04:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 04:15 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-15 04:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 04:15 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 7 task(s), about 0.0 h · status 10-15 04:15 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T04:15:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"41611ef","commit":"dc6f94e","head_moved":"2026-10-15T04:07:37+00:00","last_fetch":"2026-10-15T04:15:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":12.07,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.8,"restarts":94,"service":"analyzer","state":"running","uptime_s":204},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":4.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":377832},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.6,"restarts":0,"service":"db","state":"running","uptime_s":291819},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":4.8,"restarts":0,"service":"harvester","state":"running","uptime_s":21110},{"commit":null,"cpu_pct":19.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":13.3,"restarts":30,"service":"lab-api","state":"running","uptime_s":9833},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":88.6,"restarts":36,"service":"lab-sync","state":"running","uptime_s":9887},{"commit":null,"cpu_pct":603.23,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2528.3,"restarts":37,"service":"research","state":"running","uptime_s":9839},{"commit":"a21d6984b525","cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":98.6,"restarts":0,"service":"trader","state":"running","uptime_s":90401}],"cron":{"lab_ops":{"at":"2026-10-15T04:14:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T04:15:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-15T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.41,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":7,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T04:15:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T04:15:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
