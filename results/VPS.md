# VPS · 2026-10-12 11:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 38m · restarts 22 · CPU 0.0% · mem 320 MiB of 768 MiB (42%)
- **autoheal** running (healthy) · up 1d 16h · restarts 0 · CPU 1.0% · mem 8 MiB of 64 MiB (12%)
- **db** running (healthy) · up 16h 18m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 1d 2h · restarts 0 · CPU 22.0% · mem 567 MiB of 1024 MiB (55%)
- **lab-api** running (healthy) · up 9h 42m · restarts 16 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **lab-sync** running · up 9h 43m · restarts 22 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 9h 42m · restarts 23 · CPU 0.0% · mem 271 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 8h 21m · restarts 0 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 5.04 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ de1e347 (code 737a6e7) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-12 11:29 UTC (0m ago) · HEAD last moved 10-12 11:19 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 1a80d4c · main's code 737a6e7

## Cron
- lab_ops: last 10-12 11:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 11:30 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-12 11:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 11:29 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader e10259ccb938 · Lab e10259ccb938 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 11:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T11:30:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"737a6e7","commit":"de1e347","head_moved":"2026-10-12T11:19:18+00:00","last_fetch":"2026-10-12T11:29:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":320.3,"restarts":22,"service":"analyzer","state":"running","uptime_s":34733},{"commit":null,"cpu_pct":0.97,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":144733},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.3,"restarts":0,"service":"db","state":"running","uptime_s":58720},{"commit":null,"cpu_pct":22.04,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":566.7,"restarts":0,"service":"harvester","state":"running","uptime_s":94462},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.3,"restarts":16,"service":"lab-api","state":"running","uptime_s":34942},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.1,"restarts":22,"service":"lab-sync","state":"running","uptime_s":34988},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":271.0,"restarts":23,"service":"research","state":"running","uptime_s":34950},{"commit":"1a80d4ccc6b8","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":0,"service":"trader","state":"running","uptime_s":30108}],"cron":{"lab_ops":{"at":"2026-10-12T11:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T11:30:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-12T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.04,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T11:29:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e10259ccb938","bundle_pending":null,"lab_bundle":"e10259ccb938","last_ok":"2026-10-12T11:29:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
