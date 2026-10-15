# VPS · 2026-10-15 05:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 120 · CPU 19.2% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 10h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 10h · restarts 0 · CPU 0.0% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 7h 33m · restarts 0 · CPU 0.0% · mem 6 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 4h 25m · restarts 30 · CPU 0.3% · mem 14 MiB of 256 MiB (5%)
- **lab-sync** running · up 4h 26m · restarts 36 · CPU 0.0% · mem 101 MiB of 256 MiB (39%)
- **research** running · up 4h 25m · restarts 37 · CPU 377.8% · mem 1957 MiB of 5632 MiB (35%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 1.8% · mem 102 MiB of 256 MiB (40%)

## Disk
- data/: 5.5 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ fc2f29a (code 41611ef) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-15 05:56 UTC (0m ago) · HEAD last moved 10-15 05:42 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 05:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 05:55 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-15 05:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 05:56 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 35 task(s), about 0.0 h · status 10-15 05:57 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T05:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"41611ef","commit":"fc2f29a","head_moved":"2026-10-15T05:42:20+00:00","last_fetch":"2026-10-15T05:56:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":19.21,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.8,"restarts":120,"service":"analyzer","state":"running","uptime_s":116},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":383951},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.8,"restarts":0,"service":"db","state":"running","uptime_s":297938},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":6.2,"restarts":0,"service":"harvester","state":"running","uptime_s":27229},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.0,"restarts":30,"service":"lab-api","state":"running","uptime_s":15952},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.6,"restarts":36,"service":"lab-sync","state":"running","uptime_s":16006},{"commit":null,"cpu_pct":377.81,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1956.9,"restarts":37,"service":"research","state":"running","uptime_s":15958},{"commit":"a21d6984b525","cpu_pct":1.81,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":102.2,"restarts":0,"service":"trader","state":"running","uptime_s":96520}],"cron":{"lab_ops":{"at":"2026-10-15T05:56:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T05:55:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-15T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.5,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":35,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T05:57:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T05:56:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
