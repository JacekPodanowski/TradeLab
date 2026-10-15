# VPS · 2026-10-15 02:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 22m · restarts 88 · CPU 0.0% · mem 26 MiB of 768 MiB (3%)
- **autoheal** running (healthy) · up 4d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 3d 7h · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (7%)
- **harvester** running · up 4h 34m · restarts 0 · CPU 88.3% · mem 627 MiB of 1024 MiB (61%)
- **lab-api** running (healthy) · up 1h 26m · restarts 30 · CPU 0.3% · mem 34 MiB of 256 MiB (13%)
- **lab-sync** running · up 1h 27m · restarts 36 · CPU 0.0% · mem 97 MiB of 256 MiB (38%)
- **research** running · up 1h 26m · restarts 37 · CPU 340.7% · mem 2979 MiB of 5632 MiB (53%)
- **trader** running (healthy) · up 23h 49m · restarts 0 · CPU 10.3% · mem 74 MiB of 256 MiB (29%)

## Disk
- data/: 5.4 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 87cfe8d (code 41611ef) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-15 02:57 UTC (0m ago) · HEAD last moved 10-15 02:49 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 02:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 02:55 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-15 02:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 02:57 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 17c08321fe28 · Lab 17c08321fe28 · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 10-15 02:58 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T02:58:02+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"41611ef","commit":"87cfe8d","head_moved":"2026-10-15T02:49:01+00:00","last_fetch":"2026-10-15T02:57:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":26.2,"restarts":88,"service":"analyzer","state":"running","uptime_s":4935},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":373212},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":23.8,"restarts":0,"service":"db","state":"running","uptime_s":287198},{"commit":null,"cpu_pct":88.3,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":626.9,"restarts":0,"service":"harvester","state":"running","uptime_s":16490},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":34.2,"restarts":30,"service":"lab-api","state":"running","uptime_s":5213},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":97.0,"restarts":36,"service":"lab-sync","state":"running","uptime_s":5267},{"commit":null,"cpu_pct":340.7,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2978.8,"restarts":37,"service":"research","state":"running","uptime_s":5218},{"commit":"a21d6984b525","cpu_pct":10.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.8,"restarts":0,"service":"trader","state":"running","uptime_s":85780}],"cron":{"lab_ops":{"at":"2026-10-15T02:57:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T02:55:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-15T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.4,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T02:58:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"17c08321fe28","bundle_pending":null,"lab_bundle":"17c08321fe28","last_ok":"2026-10-15T02:57:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
