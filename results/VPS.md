# VPS · 2026-10-12 05:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 38m · restarts 22 · CPU 0.0% · mem 246 MiB of 768 MiB (32%)
- **autoheal** running (healthy) · up 1d 10h · restarts 0 · CPU 9.8% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 10h 18m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 20h 14m · restarts 0 · CPU 0.0% · mem 41 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 3h 42m · restarts 16 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 43m · restarts 22 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 3h 42m · restarts 23 · CPU 0.0% · mem 286 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 2h 21m · restarts 0 · CPU 0.4% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 5.04 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.8 of 95.8 GB used

## Checkout
- main @ 8e6a4ae (code 737a6e7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 05:29 UTC (0m ago) · HEAD last moved 10-12 05:23 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 1a80d4c · main's code 737a6e7

## Cron
- lab_ops: last 10-12 05:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 05:30 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-12 05:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 05:29 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader ec124a5992c1 · Lab ec124a5992c1 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 05:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T05:30:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"737a6e7","commit":"8e6a4ae","head_moved":"2026-10-12T05:23:29+00:00","last_fetch":"2026-10-12T05:29:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":246.1,"restarts":22,"service":"analyzer","state":"running","uptime_s":13133},{"commit":null,"cpu_pct":9.83,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":123133},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":37119},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":41.1,"restarts":0,"service":"harvester","state":"running","uptime_s":72861},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":16,"service":"lab-api","state":"running","uptime_s":13341},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.5,"restarts":22,"service":"lab-sync","state":"running","uptime_s":13388},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":286.2,"restarts":23,"service":"research","state":"running","uptime_s":13350},{"commit":"1a80d4ccc6b8","cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.0,"restarts":0,"service":"trader","state":"running","uptime_s":8508}],"cron":{"lab_ops":{"at":"2026-10-12T05:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T05:30:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-12T05:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.04,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.8},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T05:29:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ec124a5992c1","bundle_pending":null,"lab_bundle":"ec124a5992c1","last_ok":"2026-10-12T05:29:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
