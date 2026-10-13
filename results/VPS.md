# VPS · 2026-10-13 02:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 50m · restarts 28 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 7h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 3h 16m · restarts 5 · CPU 0.0% · mem 162 MiB of 1024 MiB (16%)
- **lab-api** running (healthy) · up 53m · restarts 22 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 54m · restarts 28 · CPU 0.0% · mem 76 MiB of 256 MiB (30%)
- **research** running · up 53m · restarts 29 · CPU 0.1% · mem 719 MiB of 5632 MiB (13%)
- **trader** running (healthy) · up 23h 3m · restarts 0 · CPU 0.3% · mem 74 MiB of 256 MiB (29%)

## Disk
- data/: 5.16 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ f6724d9 (code 3029cde) · behind main 0 (as of the last fetch) · 31 changed tracked file(s)
- last fetch 10-13 02:11 UTC (0m ago) · HEAD last moved 10-13 02:04 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 02:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 02:10 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-13 02:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 02:11 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 5bfe367574ec · Lab 5bfe367574ec · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 02:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T02:12:03+00:00","checkout":{"behind":0,"branch":"main","changed":31,"code_commit":"3029cde","commit":"f6724d9","head_moved":"2026-10-13T02:04:40+00:00","last_fetch":"2026-10-13T02:11:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":3048},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":197652},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.0,"restarts":0,"service":"db","state":"running","uptime_s":111639},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":162.0,"restarts":5,"service":"harvester","state":"running","uptime_s":11770},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.1,"restarts":22,"service":"lab-api","state":"running","uptime_s":3232},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":75.7,"restarts":28,"service":"lab-sync","state":"running","uptime_s":3257},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":719.1,"restarts":29,"service":"research","state":"running","uptime_s":3214},{"commit":"1a80d4ccc6b8","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.3,"restarts":0,"service":"trader","state":"running","uptime_s":83027}],"cron":{"lab_ops":{"at":"2026-10-13T02:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T02:10:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-13T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.16,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T02:11:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bfe367574ec","bundle_pending":null,"lab_bundle":"5bfe367574ec","last_ok":"2026-10-13T02:11:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
