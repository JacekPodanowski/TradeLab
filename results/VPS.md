# VPS · 2026-10-15 10:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 243 · CPU 40.9% · mem 747 MiB of 768 MiB (97%)
- **autoheal** running (healthy) · up 4d 15h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 15h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (9%)
- **harvester** running · up 12h 30m · restarts 0 · CPU 2.4% · mem 606 MiB of 1024 MiB (59%)
- **lab-api** running (healthy) · up 24m · restarts 31 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **lab-sync** running · up 24m · restarts 37 · CPU 0.0% · mem 81 MiB of 256 MiB (32%)
- **research** running · up 24m · restarts 38 · CPU 0.0% · mem 120 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 1.9% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 6d42ef6 (code ac1bfed) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-15 10:53 UTC (0m ago) · HEAD last moved 10-15 10:45 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer ac1bfed · dashboard 7d3ab9f · lab-api ac1bfed · lab-sync ac1bfed · research ac1bfed · trader a21d698 · main's code ac1bfed

## Cron
- lab_ops: last 10-15 10:53 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 10:50 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-15 10:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 10:53 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 10:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T10:54:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"ac1bfed","commit":"6d42ef6","head_moved":"2026-10-15T10:45:23+00:00","last_fetch":"2026-10-15T10:53:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ac1bfed","dashboard":"7d3ab9f","lab-api":"ac1bfed","lab-sync":"ac1bfed","research":"ac1bfed","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":40.87,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":747.2,"restarts":243,"service":"analyzer","state":"running","uptime_s":21},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":401771},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":0,"service":"db","state":"running","uptime_s":315757},{"commit":null,"cpu_pct":2.43,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":606.5,"restarts":0,"service":"harvester","state":"running","uptime_s":45049},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":31,"service":"lab-api","state":"running","uptime_s":1462},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":81.3,"restarts":37,"service":"lab-sync","state":"running","uptime_s":1472},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":119.8,"restarts":38,"service":"research","state":"running","uptime_s":1457},{"commit":"a21d6984b525","cpu_pct":1.91,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.2,"restarts":0,"service":"trader","state":"running","uptime_s":114339}],"cron":{"lab_ops":{"at":"2026-10-15T10:53:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T10:50:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-15T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T10:53:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T10:53:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
