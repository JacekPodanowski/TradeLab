# VPS · 2026-10-15 06:19 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2m · restarts 127 · CPU 36.6% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 11h · restarts 0 · CPU 0.0% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 7h 55m · restarts 0 · CPU 0.0% · mem 6 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 4h 47m · restarts 30 · CPU 0.2% · mem 18 MiB of 256 MiB (7%)
- **lab-sync** running · up 4h 48m · restarts 36 · CPU 0.1% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 4h 47m · restarts 37 · CPU 203.4% · mem 1898 MiB of 5632 MiB (34%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 0.6% · mem 102 MiB of 256 MiB (40%)

## Disk
- data/: 5.5 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 5326a32 (code 41611ef) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-15 06:18 UTC (0m ago) · HEAD last moved 10-15 06:13 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 06:18 UTC (0m ago), exit 0, 1.0 s
- lab_watchdog: last 10-15 06:15 UTC (3m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-15 06:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 06:18 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 6 task(s), about 0.0 h · status 10-15 06:19 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T06:19:01+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"41611ef","commit":"5326a32","head_moved":"2026-10-15T06:13:35+00:00","last_fetch":"2026-10-15T06:18:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":36.64,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.8,"restarts":127,"service":"analyzer","state":"running","uptime_s":127},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":385271},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.9,"restarts":0,"service":"db","state":"running","uptime_s":299257},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":6.2,"restarts":0,"service":"harvester","state":"running","uptime_s":28549},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.6,"restarts":30,"service":"lab-api","state":"running","uptime_s":17271},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.5,"restarts":36,"service":"lab-sync","state":"running","uptime_s":17325},{"commit":null,"cpu_pct":203.38,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1898.5,"restarts":37,"service":"research","state":"running","uptime_s":17277},{"commit":"a21d6984b525","cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":102.0,"restarts":0,"service":"trader","state":"running","uptime_s":97839}],"cron":{"lab_ops":{"at":"2026-10-15T06:18:03+00:00","exit":0,"seconds":1.0},"lab_watchdog":{"at":"2026-10-15T06:15:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-15T06:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.5,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":6,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T06:19:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T06:18:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
