# VPS · 2026-10-12 02:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 31m · restarts 22 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 7h · restarts 0 · CPU 4.1% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 7h 11m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 17h 7m · restarts 0 · CPU 0.0% · mem 39 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 35m · restarts 16 · CPU 0.6% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 36m · restarts 22 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 35m · restarts 23 · CPU 107.2% · mem 1015 MiB of 5632 MiB (18%)
- **trader** running (healthy) · up 1h 14m · restarts 0 · CPU 4.9% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 4.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.6 of 95.8 GB used

## Checkout
- main @ 5e1b0a0 (code 737a6e7) · behind main 0 (as of the last fetch) · 17 changed tracked file(s)
- last fetch 10-12 02:22 UTC (0m ago) · HEAD last moved 10-12 02:18 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 152d2c1 · main's code 737a6e7

## Cron
- lab_ops: last 10-12 02:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 02:20 UTC (2m ago), exit 0, 5.2 s
- trader_autodeploy: last 10-12 02:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 02:22 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 77af9036debe · Lab 77af9036debe · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-12 02:23 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T02:23:02+00:00","checkout":{"behind":0,"branch":"main","changed":17,"code_commit":"737a6e7","commit":"5e1b0a0","head_moved":"2026-10-12T02:18:01+00:00","last_fetch":"2026-10-12T02:22:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"152d2c1"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":22,"service":"analyzer","state":"running","uptime_s":1912},{"commit":null,"cpu_pct":4.09,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":111912},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":25899},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":39.3,"restarts":0,"service":"harvester","state":"running","uptime_s":61641},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":16,"service":"lab-api","state":"running","uptime_s":2120},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":83.9,"restarts":22,"service":"lab-sync","state":"running","uptime_s":2167},{"commit":null,"cpu_pct":107.23,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1015.0,"restarts":23,"service":"research","state":"running","uptime_s":2129},{"commit":"152d2c1b81c4","cpu_pct":4.9,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.9,"restarts":0,"service":"trader","state":"running","uptime_s":4475}],"cron":{"lab_ops":{"at":"2026-10-12T02:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T02:20:07+00:00","exit":0,"seconds":5.2},"trader_autodeploy":{"at":"2026-10-12T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":4.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.6},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T02:23:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"77af9036debe","bundle_pending":null,"lab_bundle":"77af9036debe","last_ok":"2026-10-12T02:22:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
