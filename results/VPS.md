# VPS · 2026-10-15 11:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2m · restarts 246 · CPU 48.5% · mem 768 MiB of 768 MiB (100%)
- **autoheal** running (healthy) · up 4d 15h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 15h · restarts 0 · CPU 0.1% · mem 30 MiB of 320 MiB (9%)
- **harvester** running · up 12h 41m · restarts 0 · CPU 28.8% · mem 649 MiB of 1024 MiB (63%)
- **lab-api** running (healthy) · up 35m · restarts 31 · CPU 1.3% · mem 69 MiB of 256 MiB (27%)
- **lab-sync** running · up 35m · restarts 37 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 35m · restarts 38 · CPU 126.6% · mem 845 MiB of 5632 MiB (15%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 4.8% · mem 101 MiB of 256 MiB (39%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ c2b11f0 (code ac1bfed) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-15 11:04 UTC (0m ago) · HEAD last moved 10-15 11:01 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer ac1bfed · dashboard 7d3ab9f · lab-api ac1bfed · lab-sync ac1bfed · research ac1bfed · trader a21d698 · main's code ac1bfed

## Cron
- lab_ops: last 10-15 11:04 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 11:05 UTC (-1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-15 10:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 11:04 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader c01f581ff926 · Lab c01f581ff926 · the same

## Research
- ON (default: default on) · queue 44 task(s), about 0.0 h · status 10-15 11:05 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T11:05:01+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"ac1bfed","commit":"c2b11f0","head_moved":"2026-10-15T11:01:08+00:00","last_fetch":"2026-10-15T11:04:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ac1bfed","dashboard":"7d3ab9f","lab-api":"ac1bfed","lab-sync":"ac1bfed","research":"ac1bfed","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":48.53,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":768.0,"restarts":246,"service":"analyzer","state":"running","uptime_s":124},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":402431},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":29.9,"restarts":0,"service":"db","state":"running","uptime_s":316418},{"commit":null,"cpu_pct":28.79,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":649.0,"restarts":0,"service":"harvester","state":"running","uptime_s":45709},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":31,"service":"lab-api","state":"running","uptime_s":2122},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.5,"restarts":37,"service":"lab-sync","state":"running","uptime_s":2132},{"commit":null,"cpu_pct":126.58,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":845.3,"restarts":38,"service":"research","state":"running","uptime_s":2118},{"commit":"a21d6984b525","cpu_pct":4.77,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.6,"restarts":0,"service":"trader","state":"running","uptime_s":115000}],"cron":{"lab_ops":{"at":"2026-10-15T11:04:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T11:05:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-15T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":44,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T11:05:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c01f581ff926","bundle_pending":null,"lab_bundle":"c01f581ff926","last_ok":"2026-10-15T11:04:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
