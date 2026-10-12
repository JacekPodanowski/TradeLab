# VPS · 2026-10-12 01:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 22 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 6h 45m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 16h 41m · restarts 0 · CPU 23.0% · mem 606 MiB of 1024 MiB (59%)
- **lab-api** running (healthy) · up 9m · restarts 16 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 22 · CPU 0.0% · mem 64 MiB of 256 MiB (25%)
- **research** running · up 9m · restarts 23 · CPU 0.0% · mem 96 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 48m · restarts 0 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)

## Disk
- data/: 4.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.6 of 95.8 GB used

## Checkout
- main @ a061e0d (code 737a6e7) · behind main 0 (as of the last fetch) · 16 changed tracked file(s)
- last fetch 10-12 01:56 UTC (0m ago) · HEAD last moved 10-12 01:47 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 152d2c1 · main's code 737a6e7

## Cron
- lab_ops: last 10-12 01:56 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-12 01:55 UTC (2m ago), exit 0, 0.5 s
- trader_autodeploy: last 10-12 01:08 UTC (48m ago), exit 0, 85.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 01:56 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 00c8fc4641f2 · Lab 00c8fc4641f2 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 01:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T01:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":16,"code_commit":"737a6e7","commit":"a061e0d","head_moved":"2026-10-12T01:47:01+00:00","last_fetch":"2026-10-12T01:56:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"152d2c1"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":22,"service":"analyzer","state":"running","uptime_s":352},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":110352},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":24339},{"commit":null,"cpu_pct":23.01,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":605.5,"restarts":0,"service":"harvester","state":"running","uptime_s":60081},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":16,"service":"lab-api","state":"running","uptime_s":560},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":63.7,"restarts":22,"service":"lab-sync","state":"running","uptime_s":607},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":95.6,"restarts":23,"service":"research","state":"running","uptime_s":569},{"commit":"152d2c1b81c4","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.9,"restarts":0,"service":"trader","state":"running","uptime_s":2915}],"cron":{"lab_ops":{"at":"2026-10-12T01:56:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-12T01:55:01+00:00","exit":0,"seconds":0.5},"trader_autodeploy":{"at":"2026-10-12T01:08:28+00:00","exit":0,"seconds":85.8}},"disk":{"data_gb":4.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.6},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T01:56:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"00c8fc4641f2","bundle_pending":null,"lab_bundle":"00c8fc4641f2","last_ok":"2026-10-12T01:56:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
