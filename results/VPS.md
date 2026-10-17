# VPS · 2026-10-17 12:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 40m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 16h · restarts 0 · CPU 7.4% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 16h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 30m · restarts 5 · CPU 13.0% · mem 405 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 43m · restarts 7 · CPU 0.8% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 7 · CPU 0.0% · mem 89 MiB of 256 MiB (35%)
- **research** running · up 42m · restarts 7 · CPU 187.5% · mem 2168 MiB of 4608 MiB (47%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.6% · mem 200 MiB of 256 MiB (78%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 3a311c3 (code 93ccc8d) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 12:00 UTC (0m ago) · HEAD last moved 10-17 11:48 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 12:00 UTC (1m ago), exit 0, 0.7 s
- lab_watchdog: last 10-17 12:00 UTC (0m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-17 11:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 12:00 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 630d92ba07f0 · Lab 630d92ba07f0 · the same

## Research
- ON (default: default on) · queue 122 task(s), about 0.0 h · status 10-17 12:01 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T12:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"93ccc8d","commit":"3a311c3","head_moved":"2026-10-17T11:48:51+00:00","last_fetch":"2026-10-17T12:00:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":70.5,"restarts":7,"service":"analyzer","state":"running","uptime_s":2414},{"commit":null,"cpu_pct":7.37,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":578592},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":492579},{"commit":null,"cpu_pct":13.02,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":405.2,"restarts":5,"service":"harvester","state":"running","uptime_s":5451},{"commit":null,"cpu_pct":0.78,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":7,"service":"lab-api","state":"running","uptime_s":2625},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.0,"restarts":7,"service":"lab-sync","state":"running","uptime_s":2626},{"commit":null,"cpu_pct":187.53,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2167.8,"restarts":7,"service":"research","state":"running","uptime_s":2571},{"commit":"a21d6984b525","cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":200.1,"restarts":0,"service":"trader","state":"running","uptime_s":87737}],"cron":{"lab_ops":{"at":"2026-10-17T12:00:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-17T12:00:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-17T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":122,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T12:01:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"630d92ba07f0","bundle_pending":null,"lab_bundle":"630d92ba07f0","last_ok":"2026-10-17T12:00:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
