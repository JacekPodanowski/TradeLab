# VPS · 2026-10-12 03:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 26m · restarts 22 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 8h 6m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 18h 2m · restarts 0 · CPU 2.3% · mem 595 MiB of 1024 MiB (58%)
- **lab-api** running (healthy) · up 1h 30m · restarts 16 · CPU 1.0% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 31m · restarts 22 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 1h 30m · restarts 23 · CPU 0.0% · mem 260 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 9m · restarts 0 · CPU 0.3% · mem 55 MiB of 256 MiB (22%)

## Disk
- data/: 4.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.8 of 95.8 GB used

## Checkout
- main @ 1a80d4c (code 737a6e7) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-12 03:17 UTC (0m ago) · HEAD last moved 10-12 03:04 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 1a80d4c · main's code 737a6e7

## Cron
- lab_ops: last 10-12 03:17 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-12 03:15 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-12 03:08 UTC (9m ago), exit 0, 74.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 03:17 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 0b8d05258fb4 · Lab 0b8d05258fb4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 03:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T03:18:04+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"737a6e7","commit":"1a80d4c","head_moved":"2026-10-12T03:04:25+00:00","last_fetch":"2026-10-12T03:17:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":22,"service":"analyzer","state":"running","uptime_s":5214},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":115214},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":29201},{"commit":null,"cpu_pct":2.32,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":594.8,"restarts":0,"service":"harvester","state":"running","uptime_s":64943},{"commit":null,"cpu_pct":0.98,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":16,"service":"lab-api","state":"running","uptime_s":5422},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.0,"restarts":22,"service":"lab-sync","state":"running","uptime_s":5469},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":259.5,"restarts":23,"service":"research","state":"running","uptime_s":5431},{"commit":"1a80d4ccc6b8","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":55.3,"restarts":0,"service":"trader","state":"running","uptime_s":589}],"cron":{"lab_ops":{"at":"2026-10-12T03:17:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-12T03:15:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-12T03:08:16+00:00","exit":0,"seconds":74.2}},"disk":{"data_gb":4.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.8},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T03:17:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"0b8d05258fb4","bundle_pending":null,"lab_bundle":"0b8d05258fb4","last_ok":"2026-10-12T03:17:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
