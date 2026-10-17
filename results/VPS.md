# VPS · 2026-10-17 12:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 5m · restarts 7 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 17h · restarts 0 · CPU 6.2% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 17h · restarts 0 · CPU 9.1% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 55m · restarts 5 · CPU 1.7% · mem 393 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 1h 8m · restarts 7 · CPU 30.0% · mem 74 MiB of 256 MiB (29%)
- **lab-sync** running · up 1h 8m · restarts 7 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 7m · restarts 7 · CPU 304.4% · mem 2859 MiB of 4608 MiB (62%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.3% · mem 199 MiB of 256 MiB (78%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 6bb456d (code 93ccc8d) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-17 12:25 UTC (0m ago) · HEAD last moved 10-17 12:20 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 12:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 12:25 UTC (1m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-17 12:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 12:25 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 630d92ba07f0 · Lab 630d92ba07f0 · the same

## Research
- ON (default: default on) · queue 716 task(s), about 0.4 h · status 10-17 12:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T12:26:04+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"93ccc8d","commit":"6bb456d","head_moved":"2026-10-17T12:20:25+00:00","last_fetch":"2026-10-17T12:25:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":7,"service":"analyzer","state":"running","uptime_s":3916},{"commit":null,"cpu_pct":6.24,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":580094},{"commit":null,"cpu_pct":9.12,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.4,"restarts":0,"service":"db","state":"running","uptime_s":494081},{"commit":null,"cpu_pct":1.74,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":393.1,"restarts":5,"service":"harvester","state":"running","uptime_s":6953},{"commit":null,"cpu_pct":30.01,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.2,"restarts":7,"service":"lab-api","state":"running","uptime_s":4127},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.2,"restarts":7,"service":"lab-sync","state":"running","uptime_s":4128},{"commit":null,"cpu_pct":304.35,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2859.0,"restarts":7,"service":"research","state":"running","uptime_s":4073},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":199.2,"restarts":0,"service":"trader","state":"running","uptime_s":89239}],"cron":{"lab_ops":{"at":"2026-10-17T12:25:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T12:25:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-17T12:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.4,"queue_tasks":716,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T12:25:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"630d92ba07f0","bundle_pending":null,"lab_bundle":"630d92ba07f0","last_ok":"2026-10-17T12:25:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
