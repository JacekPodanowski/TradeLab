# VPS · 2026-10-15 06:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2m · restarts 134 · CPU 59.7% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 11h · restarts 0 · CPU 4.9% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 11h · restarts 0 · CPU 6.3% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 8h 17m · restarts 0 · CPU 0.0% · mem 6 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 5h 9m · restarts 30 · CPU 0.4% · mem 18 MiB of 256 MiB (7%)
- **lab-sync** running · up 5h 10m · restarts 36 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 5h 9m · restarts 37 · CPU 229.2% · mem 1625 MiB of 5632 MiB (29%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 0.8% · mem 101 MiB of 256 MiB (40%)

## Disk
- data/: 5.51 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 4c3e88a (code 41611ef) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-15 06:40 UTC (0m ago) · HEAD last moved 10-15 06:29 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 06:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 06:40 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-15 06:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 06:40 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 52 task(s), about 0.0 h · status 10-15 06:41 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T06:41:01+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"41611ef","commit":"4c3e88a","head_moved":"2026-10-15T06:29:14+00:00","last_fetch":"2026-10-15T06:40:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":59.74,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.9,"restarts":134,"service":"analyzer","state":"running","uptime_s":146},{"commit":null,"cpu_pct":4.91,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":386591},{"commit":null,"cpu_pct":6.27,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.9,"restarts":0,"service":"db","state":"running","uptime_s":300578},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":6.2,"restarts":0,"service":"harvester","state":"running","uptime_s":29869},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.7,"restarts":30,"service":"lab-api","state":"running","uptime_s":18592},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.0,"restarts":36,"service":"lab-sync","state":"running","uptime_s":18646},{"commit":null,"cpu_pct":229.22,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1625.1,"restarts":37,"service":"research","state":"running","uptime_s":18598},{"commit":"a21d6984b525","cpu_pct":0.83,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":101.2,"restarts":0,"service":"trader","state":"running","uptime_s":99160}],"cron":{"lab_ops":{"at":"2026-10-15T06:40:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T06:40:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-15T06:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.51,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":52,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T06:41:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T06:40:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
