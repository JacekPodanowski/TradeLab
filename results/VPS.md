# VPS · 2026-10-12 04:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 43m · restarts 22 · CPU 0.0% · mem 254 MiB of 768 MiB (33%)
- **autoheal** running (healthy) · up 1d 9h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 9h 23m · restarts 0 · CPU 4.9% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 19h 19m · restarts 0 · CPU 0.0% · mem 41 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 2h 47m · restarts 16 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 48m · restarts 22 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 2h 47m · restarts 23 · CPU 0.0% · mem 277 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1h 26m · restarts 0 · CPU 0.2% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 5.04 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.8 of 95.8 GB used

## Checkout
- main @ 0c0a8f0 (code 737a6e7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-12 04:34 UTC (0m ago) · HEAD last moved 10-12 04:21 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 1a80d4c · main's code 737a6e7

## Cron
- lab_ops: last 10-12 04:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 04:35 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-12 04:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 04:34 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader ec124a5992c1 · Lab ec124a5992c1 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 04:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T04:35:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"737a6e7","commit":"0c0a8f0","head_moved":"2026-10-12T04:21:46+00:00","last_fetch":"2026-10-12T04:34:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":254.0,"restarts":22,"service":"analyzer","state":"running","uptime_s":9832},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":119832},{"commit":null,"cpu_pct":4.87,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":33819},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":41.1,"restarts":0,"service":"harvester","state":"running","uptime_s":69561},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":16,"service":"lab-api","state":"running","uptime_s":10041},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":92.7,"restarts":22,"service":"lab-sync","state":"running","uptime_s":10087},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":276.6,"restarts":23,"service":"research","state":"running","uptime_s":10049},{"commit":"1a80d4ccc6b8","cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.1,"restarts":0,"service":"trader","state":"running","uptime_s":5207}],"cron":{"lab_ops":{"at":"2026-10-12T04:34:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T04:35:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-12T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.04,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.8},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T04:34:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ec124a5992c1","bundle_pending":null,"lab_bundle":"ec124a5992c1","last_ok":"2026-10-12T04:34:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
