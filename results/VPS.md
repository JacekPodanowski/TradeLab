# VPS · 2026-10-15 01:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 88 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 4d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 6h · restarts 0 · CPU 13.8% · mem 30 MiB of 320 MiB (9%)
- **harvester** running · up 3h 17m · restarts 0 · CPU 0.0% · mem 158 MiB of 1024 MiB (15%)
- **lab-api** running (healthy) · up 9m · restarts 30 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **lab-sync** running · up 10m · restarts 36 · CPU 0.0% · mem 74 MiB of 256 MiB (29%)
- **research** running · up 9m · restarts 37 · CPU 305.2% · mem 2301 MiB of 5632 MiB (41%)
- **trader** running (healthy) · up 22h 32m · restarts 0 · CPU 0.2% · mem 61 MiB of 256 MiB (24%)

## Disk
- data/: 5.4 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 158a39a (code 41611ef) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-15 01:40 UTC (0m ago) · HEAD last moved 10-15 01:36 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 01:40 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-15 01:40 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-15 01:07 UTC (33m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 01:40 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 6de266ba87da · Lab 6de266ba87da · the same

## Research
- ON (default: default on) · queue 5 task(s), about 0.0 h · status 10-15 01:41 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T01:41:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"41611ef","commit":"158a39a","head_moved":"2026-10-15T01:36:43+00:00","last_fetch":"2026-10-15T01:40:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":88,"service":"analyzer","state":"running","uptime_s":316},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":368592},{"commit":null,"cpu_pct":13.83,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.0,"restarts":0,"service":"db","state":"running","uptime_s":282579},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":158.0,"restarts":0,"service":"harvester","state":"running","uptime_s":11870},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.0,"restarts":30,"service":"lab-api","state":"running","uptime_s":593},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":73.6,"restarts":36,"service":"lab-sync","state":"running","uptime_s":647},{"commit":null,"cpu_pct":305.21,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2300.9,"restarts":37,"service":"research","state":"running","uptime_s":599},{"commit":"a21d6984b525","cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.0,"restarts":0,"service":"trader","state":"running","uptime_s":81161}],"cron":{"lab_ops":{"at":"2026-10-15T01:40:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-15T01:40:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-15T01:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.4,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":5,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T01:41:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6de266ba87da","bundle_pending":null,"lab_bundle":"6de266ba87da","last_ok":"2026-10-15T01:40:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
