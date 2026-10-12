# VPS · 2026-10-12 03:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 48m · restarts 22 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 8h 28m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 18h 24m · restarts 0 · CPU 114.7% · mem 648 MiB of 1024 MiB (63%)
- **lab-api** running (healthy) · up 1h 52m · restarts 16 · CPU 0.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 53m · restarts 22 · CPU 0.0% · mem 86 MiB of 256 MiB (33%)
- **research** running · up 1h 52m · restarts 23 · CPU 0.0% · mem 281 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 31m · restarts 0 · CPU 2.7% · mem 56 MiB of 256 MiB (22%)

## Disk
- data/: 4.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.8 of 95.8 GB used

## Checkout
- main @ 59c8c68 (code 737a6e7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 03:39 UTC (0m ago) · HEAD last moved 10-12 03:35 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 1a80d4c · main's code 737a6e7

## Cron
- lab_ops: last 10-12 03:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 03:40 UTC (0m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-12 03:08 UTC (31m ago), exit 0, 74.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 03:39 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader d5382e350ee3 · Lab d5382e350ee3 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 03:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T03:40:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"737a6e7","commit":"59c8c68","head_moved":"2026-10-12T03:35:21+00:00","last_fetch":"2026-10-12T03:39:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":22,"service":"analyzer","state":"running","uptime_s":6532},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":116532},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.6,"restarts":0,"service":"db","state":"running","uptime_s":30519},{"commit":null,"cpu_pct":114.71,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":648.3,"restarts":0,"service":"harvester","state":"running","uptime_s":66261},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":16,"service":"lab-api","state":"running","uptime_s":6740},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.6,"restarts":22,"service":"lab-sync","state":"running","uptime_s":6787},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":280.8,"restarts":23,"service":"research","state":"running","uptime_s":6749},{"commit":"1a80d4ccc6b8","cpu_pct":2.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":55.7,"restarts":0,"service":"trader","state":"running","uptime_s":1907}],"cron":{"lab_ops":{"at":"2026-10-12T03:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T03:40:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-12T03:08:16+00:00","exit":0,"seconds":74.2}},"disk":{"data_gb":4.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.8},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T03:39:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d5382e350ee3","bundle_pending":null,"lab_bundle":"d5382e350ee3","last_ok":"2026-10-12T03:39:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
