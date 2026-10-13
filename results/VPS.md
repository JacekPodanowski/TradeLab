# VPS · 2026-10-13 02:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 12m · restarts 28 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 7h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 7h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 3h 38m · restarts 5 · CPU 0.0% · mem 159 MiB of 1024 MiB (16%)
- **lab-api** running (healthy) · up 1h 15m · restarts 22 · CPU 0.2% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 16m · restarts 28 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 1h 15m · restarts 29 · CPU 4.1% · mem 864 MiB of 5632 MiB (15%)
- **trader** running (healthy) · up 23h 25m · restarts 0 · CPU 0.3% · mem 74 MiB of 256 MiB (29%)

## Disk
- data/: 5.18 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ bde5228 (code 3029cde) · behind main 0 (as of the last fetch) · 27 changed tracked file(s)
- last fetch 10-13 02:33 UTC (0m ago) · HEAD last moved 10-13 02:20 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 02:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 02:30 UTC (3m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-13 02:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 02:33 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 33e865bba608 · Lab 33e865bba608 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 02:34 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T02:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":27,"code_commit":"3029cde","commit":"bde5228","head_moved":"2026-10-13T02:20:22+00:00","last_fetch":"2026-10-13T02:33:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":4367},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":198972},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.2,"restarts":0,"service":"db","state":"running","uptime_s":112959},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":159.1,"restarts":5,"service":"harvester","state":"running","uptime_s":13090},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":22,"service":"lab-api","state":"running","uptime_s":4552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.0,"restarts":28,"service":"lab-sync","state":"running","uptime_s":4577},{"commit":null,"cpu_pct":4.1,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":864.2,"restarts":29,"service":"research","state":"running","uptime_s":4534},{"commit":"1a80d4ccc6b8","cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.5,"restarts":0,"service":"trader","state":"running","uptime_s":84347}],"cron":{"lab_ops":{"at":"2026-10-13T02:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T02:30:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-13T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.18,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T02:34:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"33e865bba608","bundle_pending":null,"lab_bundle":"33e865bba608","last_ok":"2026-10-13T02:33:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
