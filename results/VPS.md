# VPS · 2026-10-12 02:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 53m · restarts 22 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 7h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 7h 33m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 17h 29m · restarts 0 · CPU 15.9% · mem 626 MiB of 1024 MiB (61%)
- **lab-api** running (healthy) · up 57m · restarts 16 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 58m · restarts 22 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 57m · restarts 23 · CPU 0.0% · mem 245 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1h 36m · restarts 0 · CPU 1.6% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 4.98 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.6 of 95.8 GB used

## Checkout
- main @ a3e0de2 (code 737a6e7) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-12 02:44 UTC (0m ago) · HEAD last moved 10-12 02:33 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 152d2c1 · main's code 737a6e7

## Cron
- lab_ops: last 10-12 02:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 02:45 UTC (0m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-12 02:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 02:44 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader e460e022e441 · Lab e460e022e441 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 02:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T02:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"737a6e7","commit":"a3e0de2","head_moved":"2026-10-12T02:33:30+00:00","last_fetch":"2026-10-12T02:44:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"152d2c1"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":22,"service":"analyzer","state":"running","uptime_s":3232},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":113232},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":27219},{"commit":null,"cpu_pct":15.9,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":626.0,"restarts":0,"service":"harvester","state":"running","uptime_s":62961},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":16,"service":"lab-api","state":"running","uptime_s":3440},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.4,"restarts":22,"service":"lab-sync","state":"running","uptime_s":3487},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":245.0,"restarts":23,"service":"research","state":"running","uptime_s":3449},{"commit":"152d2c1b81c4","cpu_pct":1.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.0,"restarts":0,"service":"trader","state":"running","uptime_s":5795}],"cron":{"lab_ops":{"at":"2026-10-12T02:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T02:45:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-12T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":4.98,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.6},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T02:44:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e460e022e441","bundle_pending":null,"lab_bundle":"e460e022e441","last_ok":"2026-10-12T02:44:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
