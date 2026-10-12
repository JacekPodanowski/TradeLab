# VPS · 2026-10-12 04:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 21m · restarts 22 · CPU 0.0% · mem 256 MiB of 768 MiB (33%)
- **autoheal** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 9h 1m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 18h 57m · restarts 0 · CPU 0.0% · mem 157 MiB of 1024 MiB (15%)
- **lab-api** running (healthy) · up 2h 25m · restarts 16 · CPU 0.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 26m · restarts 22 · CPU 0.2% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 2h 25m · restarts 23 · CPU 0.0% · mem 279 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1h 4m · restarts 0 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 5.04 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.8 of 95.8 GB used

## Checkout
- main @ 59f04d4 (code 737a6e7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 04:12 UTC (0m ago) · HEAD last moved 10-12 04:06 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 1a80d4c · main's code 737a6e7

## Cron
- lab_ops: last 10-12 04:12 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-12 04:10 UTC (3m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-12 04:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 04:12 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader ec124a5992c1 · Lab ec124a5992c1 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 04:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T04:13:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"737a6e7","commit":"59f04d4","head_moved":"2026-10-12T04:06:17+00:00","last_fetch":"2026-10-12T04:12:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":256.1,"restarts":22,"service":"analyzer","state":"running","uptime_s":8512},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":118512},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":32499},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":156.9,"restarts":0,"service":"harvester","state":"running","uptime_s":68241},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":16,"service":"lab-api","state":"running","uptime_s":8721},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.7,"restarts":22,"service":"lab-sync","state":"running","uptime_s":8767},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":279.0,"restarts":23,"service":"research","state":"running","uptime_s":8729},{"commit":"1a80d4ccc6b8","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.1,"restarts":0,"service":"trader","state":"running","uptime_s":3887}],"cron":{"lab_ops":{"at":"2026-10-12T04:12:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-12T04:10:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-12T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.04,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.8},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T04:12:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ec124a5992c1","bundle_pending":null,"lab_bundle":"ec124a5992c1","last_ok":"2026-10-12T04:12:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
