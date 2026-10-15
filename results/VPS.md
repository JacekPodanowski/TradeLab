# VPS · 2026-10-15 02:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 38m · restarts 88 · CPU 0.0% · mem 44 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 4d 6h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (3%)
- **db** running (healthy) · up 3d 7h · restarts 0 · CPU 0.0% · mem 15 MiB of 320 MiB (5%)
- **harvester** running · up 3h 50m · restarts 0 · CPU 2.7% · mem 564 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 42m · restarts 30 · CPU 0.3% · mem 60 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 36 · CPU 0.0% · mem 80 MiB of 256 MiB (31%)
- **research** running · up 42m · restarts 37 · CPU 433.9% · mem 4258 MiB of 5632 MiB (76%)
- **trader** running (healthy) · up 23h 5m · restarts 0 · CPU 1.8% · mem 73 MiB of 256 MiB (29%)

## Disk
- data/: 5.4 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 122a069 (code 41611ef) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 10-15 02:13 UTC (0m ago) · HEAD last moved 10-15 02:01 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 02:13 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 02:10 UTC (3m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-15 02:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 02:13 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 8e758a5ba16b · Lab 8e758a5ba16b · the same

## Research
- ON (default: default on) · queue 44 task(s), about 0.0 h · status 10-15 02:14 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T02:14:03+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"41611ef","commit":"122a069","head_moved":"2026-10-15T02:01:57+00:00","last_fetch":"2026-10-15T02:13:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":43.9,"restarts":88,"service":"analyzer","state":"running","uptime_s":2296},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":370573},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":14.7,"restarts":0,"service":"db","state":"running","uptime_s":284559},{"commit":null,"cpu_pct":2.71,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":563.7,"restarts":0,"service":"harvester","state":"running","uptime_s":13851},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":60.4,"restarts":30,"service":"lab-api","state":"running","uptime_s":2574},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":80.5,"restarts":36,"service":"lab-sync","state":"running","uptime_s":2628},{"commit":null,"cpu_pct":433.93,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":4257.8,"restarts":37,"service":"research","state":"running","uptime_s":2579},{"commit":"a21d6984b525","cpu_pct":1.82,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.1,"restarts":0,"service":"trader","state":"running","uptime_s":83141}],"cron":{"lab_ops":{"at":"2026-10-15T02:13:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T02:10:05+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-15T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.4,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":44,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T02:14:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8e758a5ba16b","bundle_pending":null,"lab_bundle":"8e758a5ba16b","last_ok":"2026-10-15T02:13:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
