# VPS · 2026-10-15 01:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16m · restarts 88 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 4d 6h · restarts 0 · CPU 18.2% · mem 1 MiB of 64 MiB (2%)
- **db** running (healthy) · up 3d 6h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 3h 28m · restarts 0 · CPU 0.0% · mem 125 MiB of 1024 MiB (12%)
- **lab-api** running (healthy) · up 20m · restarts 30 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 36 · CPU 0.0% · mem 80 MiB of 256 MiB (31%)
- **research** running · up 20m · restarts 37 · CPU 133.7% · mem 2175 MiB of 5632 MiB (39%)
- **trader** running (healthy) · up 22h 43m · restarts 0 · CPU 0.3% · mem 78 MiB of 256 MiB (31%)

## Disk
- data/: 5.4 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 787f743 (code 41611ef) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-15 01:51 UTC (0m ago) · HEAD last moved 10-15 01:48 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 41611ef · dashboard 7d3ab9f · lab-api 41611ef · lab-sync 41611ef · research 41611ef · trader a21d698 · main's code 41611ef

## Cron
- lab_ops: last 10-15 01:51 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 01:50 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-15 01:07 UTC (44m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 01:51 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 8e758a5ba16b · Lab 8e758a5ba16b · the same

## Research
- ON (default: default on) · queue 37 task(s), about 0.0 h · status 10-15 01:51 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-10-15 01:30:15 UTC (1×): `ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)`

```json vps-facts
{"at":"2026-10-15T01:52:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"41611ef","commit":"787f743","head_moved":"2026-10-15T01:48:21+00:00","last_fetch":"2026-10-15T01:51:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"41611ef","dashboard":"7d3ab9f","lab-api":"41611ef","lab-sync":"41611ef","research":"41611ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":88,"service":"analyzer","state":"running","uptime_s":976},{"commit":null,"cpu_pct":18.21,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":369252},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":23.2,"restarts":0,"service":"db","state":"running","uptime_s":283239},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":125.2,"restarts":0,"service":"harvester","state":"running","uptime_s":12530},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":30,"service":"lab-api","state":"running","uptime_s":1253},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":79.9,"restarts":36,"service":"lab-sync","state":"running","uptime_s":1307},{"commit":null,"cpu_pct":133.7,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2175.0,"restarts":37,"service":"research","state":"running","uptime_s":1259},{"commit":"a21d6984b525","cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.2,"restarts":0,"service":"trader","state":"running","uptime_s":81821}],"cron":{"lab_ops":{"at":"2026-10-15T01:51:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T01:50:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-15T01:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.4,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-10-15 01:30:15","line":"ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":37,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T01:51:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8e758a5ba16b","bundle_pending":null,"lab_bundle":"8e758a5ba16b","last_ok":"2026-10-15T01:51:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
