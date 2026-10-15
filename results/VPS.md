# VPS · 2026-10-15 04:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2m · restarts 92 · CPU 19.2% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 8h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (1%)
- **db** running (healthy) · up 3d 8h · restarts 0 · CPU 0.0% · mem 20 MiB of 320 MiB (6%)
- **harvester** running · up 5h 40m · restarts 0 · CPU 0.0% · mem 18 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 2h 32m · restarts 30 · CPU 0.2% · mem 13 MiB of 256 MiB (5%)
- **lab-sync** running · up 2h 33m · restarts 36 · CPU 0.0% · mem 66 MiB of 256 MiB (26%)
- **research** running · up 2h 33m · restarts 37 · CPU 263.8% · mem 3718 MiB of 5632 MiB (66%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.6% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.41 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 6c75032 (code 41611ef) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-15 04:03 UTC (0m ago) · HEAD last moved 10-15 03:51 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 04:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 04:00 UTC (3m ago), exit 0, 4.0 s
- trader_autodeploy: last 10-15 03:07 UTC (56m ago), exit 0, 3.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 04:03 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 32 task(s), about 0.0 h · status 10-15 04:04 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T04:04:04+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"41611ef","commit":"6c75032","head_moved":"2026-10-15T03:51:48+00:00","last_fetch":"2026-10-15T04:03:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":19.19,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.8,"restarts":92,"service":"analyzer","state":"running","uptime_s":162},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":377173},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":20.2,"restarts":0,"service":"db","state":"running","uptime_s":291160},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":17.9,"restarts":0,"service":"harvester","state":"running","uptime_s":20451},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":13.0,"restarts":30,"service":"lab-api","state":"running","uptime_s":9174},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":65.6,"restarts":36,"service":"lab-sync","state":"running","uptime_s":9228},{"commit":null,"cpu_pct":263.79,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3718.1,"restarts":37,"service":"research","state":"running","uptime_s":9180},{"commit":"a21d6984b525","cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.5,"restarts":0,"service":"trader","state":"running","uptime_s":89742}],"cron":{"lab_ops":{"at":"2026-10-15T04:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T04:00:05+00:00","exit":0,"seconds":4.0},"trader_autodeploy":{"at":"2026-10-15T03:07:05+00:00","exit":0,"seconds":3.7}},"disk":{"data_gb":5.41,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":32,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T04:04:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T04:03:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
