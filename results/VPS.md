# VPS · 2026-10-15 02:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 49m · restarts 88 · CPU 0.0% · mem 26 MiB of 768 MiB (3%)
- **autoheal** running (healthy) · up 4d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 3d 7h · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (7%)
- **harvester** running · up 4h 1m · restarts 0 · CPU 0.0% · mem 129 MiB of 1024 MiB (13%)
- **lab-api** running (healthy) · up 53m · restarts 30 · CPU 0.2% · mem 34 MiB of 256 MiB (13%)
- **lab-sync** running · up 54m · restarts 36 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 53m · restarts 37 · CPU 418.1% · mem 3386 MiB of 5632 MiB (60%)
- **trader** running (healthy) · up 23h 16m · restarts 0 · CPU 2.0% · mem 73 MiB of 256 MiB (29%)

## Disk
- data/: 5.4 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 7bf1655 (code 41611ef) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-15 02:25 UTC (0m ago) · HEAD last moved 10-15 02:17 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 02:24 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 02:25 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-15 02:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 02:24 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 6742bd0a535d · Lab 6742bd0a535d · the same

## Research
- ON (default: default on) · queue 43 task(s), about 0.0 h · status 10-15 02:25 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T02:25:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"41611ef","commit":"7bf1655","head_moved":"2026-10-15T02:17:44+00:00","last_fetch":"2026-10-15T02:25:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":26.1,"restarts":88,"service":"analyzer","state":"running","uptime_s":2956},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":371233},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":23.7,"restarts":0,"service":"db","state":"running","uptime_s":285219},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":129.2,"restarts":0,"service":"harvester","state":"running","uptime_s":14511},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":33.8,"restarts":30,"service":"lab-api","state":"running","uptime_s":3234},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.6,"restarts":36,"service":"lab-sync","state":"running","uptime_s":3288},{"commit":null,"cpu_pct":418.15,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3386.4,"restarts":37,"service":"research","state":"running","uptime_s":3239},{"commit":"a21d6984b525","cpu_pct":2.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.2,"restarts":0,"service":"trader","state":"running","uptime_s":83801}],"cron":{"lab_ops":{"at":"2026-10-15T02:24:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T02:25:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-15T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.4,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":43,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T02:25:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6742bd0a535d","bundle_pending":null,"lab_bundle":"6742bd0a535d","last_ok":"2026-10-15T02:24:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
