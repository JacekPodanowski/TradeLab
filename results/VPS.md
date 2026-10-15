# VPS · 2026-10-15 07:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 166 · CPU 36.9% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 12h · restarts 0 · CPU 0.0% · mem 29 MiB of 320 MiB (9%)
- **harvester** running · up 9h 34m · restarts 0 · CPU 0.0% · mem 6 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 6h 26m · restarts 30 · CPU 0.4% · mem 14 MiB of 256 MiB (6%)
- **lab-sync** running · up 6h 27m · restarts 36 · CPU 0.2% · mem 96 MiB of 256 MiB (37%)
- **research** running · up 6h 26m · restarts 37 · CPU 0.1% · mem 389 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 1d 4h · restarts 0 · CPU 1.1% · mem 102 MiB of 256 MiB (40%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 720232b (code 41611ef) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 07:57 UTC (0m ago) · HEAD last moved 10-15 07:47 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 07:57 UTC (0m ago), exit 0, 0.0 s
- lab_watchdog: last 10-15 07:55 UTC (2m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-15 07:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 07:57 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 07:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T07:58:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"41611ef","commit":"720232b","head_moved":"2026-10-15T07:47:34+00:00","last_fetch":"2026-10-15T07:57:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":36.92,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.8,"restarts":166,"service":"analyzer","state":"running","uptime_s":76},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":391210},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.2,"restarts":0,"service":"db","state":"running","uptime_s":305197},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":6.3,"restarts":0,"service":"harvester","state":"running","uptime_s":34488},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.1,"restarts":30,"service":"lab-api","state":"running","uptime_s":23211},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":95.6,"restarts":36,"service":"lab-sync","state":"running","uptime_s":23265},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":389.2,"restarts":37,"service":"research","state":"running","uptime_s":23217},{"commit":"a21d6984b525","cpu_pct":1.05,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":102.3,"restarts":0,"service":"trader","state":"running","uptime_s":103779}],"cron":{"lab_ops":{"at":"2026-10-15T07:57:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-15T07:55:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-15T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T07:57:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T07:57:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
