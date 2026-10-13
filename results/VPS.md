# VPS · 2026-10-13 03:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 7m · restarts 28 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 8h · restarts 0 · CPU 4.6% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 4h 33m · restarts 5 · CPU 47.2% · mem 584 MiB of 1024 MiB (57%)
- **lab-api** running (healthy) · up 2h 10m · restarts 22 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 11m · restarts 28 · CPU 0.1% · mem 97 MiB of 256 MiB (38%)
- **research** running · up 2h 10m · restarts 29 · CPU 332.5% · mem 1320 MiB of 5632 MiB (23%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.3% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 5.18 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ f62a592 (code 3029cde) · behind main 0 (as of the last fetch) · 59 changed tracked file(s)
- last fetch 10-13 03:28 UTC (0m ago) · HEAD last moved 10-13 03:22 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 03:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 03:25 UTC (4m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-13 03:07 UTC (22m ago), exit 1, 1.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 03:28 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader f27f36353350 · Lab f27f36353350 · the same

## Research
- ON (default: default on) · queue 6 task(s), about 0.0 h · status 10-13 03:29 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T03:29:03+00:00","checkout":{"behind":0,"branch":"main","changed":59,"code_commit":"3029cde","commit":"f62a592","head_moved":"2026-10-13T03:22:34+00:00","last_fetch":"2026-10-13T03:28:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":7668},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":202273},{"commit":null,"cpu_pct":4.64,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.2,"restarts":0,"service":"db","state":"running","uptime_s":116259},{"commit":null,"cpu_pct":47.16,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":584.3,"restarts":5,"service":"harvester","state":"running","uptime_s":16390},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":7852},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.8,"restarts":28,"service":"lab-sync","state":"running","uptime_s":7877},{"commit":null,"cpu_pct":332.53,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1319.9,"restarts":29,"service":"research","state":"running","uptime_s":7835},{"commit":"1a80d4ccc6b8","cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.2,"restarts":0,"service":"trader","state":"running","uptime_s":87648}],"cron":{"lab_ops":{"at":"2026-10-13T03:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T03:25:02+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-13T03:07:02+00:00","exit":1,"seconds":1.8}},"disk":{"data_gb":5.18,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":6,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T03:29:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f27f36353350","bundle_pending":null,"lab_bundle":"f27f36353350","last_ok":"2026-10-13T03:28:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
