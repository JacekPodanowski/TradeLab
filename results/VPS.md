# VPS · 2026-10-15 10:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 239 · CPU 27.0% · mem 767 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 15h · restarts 0 · CPU 3.7% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 15h · restarts 0 · CPU 5.1% · mem 30 MiB of 320 MiB (9%)
- **harvester** running · up 12h 19m · restarts 0 · CPU 89.8% · mem 560 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 13m · restarts 31 · CPU 0.4% · mem 69 MiB of 256 MiB (27%)
- **lab-sync** running · up 13m · restarts 37 · CPU 0.1% · mem 79 MiB of 256 MiB (31%)
- **research** running · up 13m · restarts 38 · CPU 0.1% · mem 118 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 0.4% · mem 100 MiB of 256 MiB (39%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 08f90e2 (code ac1bfed) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-15 10:42 UTC (0m ago) · HEAD last moved 10-15 10:30 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer ac1bfed · dashboard 7d3ab9f · lab-api ac1bfed · lab-sync ac1bfed · research ac1bfed · trader a21d698 · main's code ac1bfed

## Cron
- lab_ops: last 10-15 10:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 10:40 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-15 10:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 10:42 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9cef5928802f · Lab 9cef5928802f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 10:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T10:43:01+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"ac1bfed","commit":"08f90e2","head_moved":"2026-10-15T10:30:41+00:00","last_fetch":"2026-10-15T10:42:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ac1bfed","dashboard":"7d3ab9f","lab-api":"ac1bfed","lab-sync":"ac1bfed","research":"ac1bfed","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":27.01,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":767.0,"restarts":239,"service":"analyzer","state":"running","uptime_s":74},{"commit":null,"cpu_pct":3.67,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":401111},{"commit":null,"cpu_pct":5.11,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":0,"service":"db","state":"running","uptime_s":315098},{"commit":null,"cpu_pct":89.78,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":560.3,"restarts":0,"service":"harvester","state":"running","uptime_s":44389},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":31,"service":"lab-api","state":"running","uptime_s":802},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":79.2,"restarts":37,"service":"lab-sync","state":"running","uptime_s":813},{"commit":null,"cpu_pct":0.14,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":117.8,"restarts":38,"service":"research","state":"running","uptime_s":798},{"commit":"a21d6984b525","cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.2,"restarts":0,"service":"trader","state":"running","uptime_s":113680}],"cron":{"lab_ops":{"at":"2026-10-15T10:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T10:40:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-15T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T10:42:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9cef5928802f","bundle_pending":null,"lab_bundle":"9cef5928802f","last_ok":"2026-10-15T10:42:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
