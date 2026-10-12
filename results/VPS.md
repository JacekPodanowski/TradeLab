# VPS · 2026-10-12 01:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 21 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 6h 30m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 16h 26m · restarts 0 · CPU 77.1% · mem 593 MiB of 1024 MiB (58%)
- **lab-api** running (healthy) · up 10m · restarts 15 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **lab-sync** running · up 10m · restarts 21 · CPU 0.0% · mem 65 MiB of 256 MiB (26%)
- **research** running · up 10m · restarts 22 · CPU 0.0% · mem 465 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 33m · restarts 0 · CPU 1.1% · mem 71 MiB of 256 MiB (28%)

## Disk
- data/: 3.81 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.6 of 95.8 GB used

## Checkout
- main @ b1302eb (code fe89890) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-12 01:41 UTC (0m ago) · HEAD last moved 10-12 01:36 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer fe89890 · dashboard 7d3ab9f · lab-api fe89890 · lab-sync fe89890 · research fe89890 · trader 152d2c1 · main's code fe89890

## Cron
- lab_ops: last 10-12 01:41 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 01:40 UTC (1m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-12 01:08 UTC (33m ago), exit 0, 85.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 01:41 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader a1fa7b08ffe9 · Lab a1fa7b08ffe9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 01:41 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T01:42:03+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"fe89890","commit":"b1302eb","head_moved":"2026-10-12T01:36:35+00:00","last_fetch":"2026-10-12T01:41:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"fe89890","dashboard":"7d3ab9f","lab-api":"fe89890","lab-sync":"fe89890","research":"fe89890","trader":"152d2c1"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":21,"service":"analyzer","state":"running","uptime_s":356},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":109453},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":23440},{"commit":null,"cpu_pct":77.07,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":593.4,"restarts":0,"service":"harvester","state":"running","uptime_s":59181},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":627},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":65.3,"restarts":21,"service":"lab-sync","state":"running","uptime_s":646},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":465.4,"restarts":22,"service":"research","state":"running","uptime_s":619},{"commit":"152d2c1b81c4","cpu_pct":1.11,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.3,"restarts":0,"service":"trader","state":"running","uptime_s":2016}],"cron":{"lab_ops":{"at":"2026-10-12T01:41:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T01:40:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-12T01:08:28+00:00","exit":0,"seconds":85.8}},"disk":{"data_gb":3.81,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.6},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T01:41:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a1fa7b08ffe9","bundle_pending":null,"lab_bundle":"a1fa7b08ffe9","last_ok":"2026-10-12T01:41:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
