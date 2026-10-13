# VPS · 2026-10-13 01:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 28 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 6h · restarts 0 · CPU 12.5% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 2h 43m · restarts 5 · CPU 0.0% · mem 156 MiB of 1024 MiB (15%)
- **lab-api** running (healthy) · up 20m · restarts 22 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 28 · CPU 0.0% · mem 74 MiB of 256 MiB (29%)
- **research** running · up 20m · restarts 29 · CPU 0.1% · mem 380 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 22h 30m · restarts 0 · CPU 0.3% · mem 73 MiB of 256 MiB (29%)

## Disk
- data/: 5.16 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.2 of 95.8 GB used

## Checkout
- main @ f37144f (code 3029cde) · behind main 0 (as of the last fetch) · 19 changed tracked file(s)
- last fetch 10-13 01:38 UTC (0m ago) · HEAD last moved 10-13 01:33 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 01:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 01:35 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-13 01:07 UTC (31m ago), exit 0, 5.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 01:38 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 7e84b31447f6 · Lab 7e84b31447f6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 01:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T01:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":19,"code_commit":"3029cde","commit":"f37144f","head_moved":"2026-10-13T01:33:34+00:00","last_fetch":"2026-10-13T01:38:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":1067},{"commit":null,"cpu_pct":12.5,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":195672},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.0,"restarts":0,"service":"db","state":"running","uptime_s":109659},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":156.4,"restarts":5,"service":"harvester","state":"running","uptime_s":9790},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.1,"restarts":22,"service":"lab-api","state":"running","uptime_s":1252},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":73.6,"restarts":28,"service":"lab-sync","state":"running","uptime_s":1277},{"commit":null,"cpu_pct":0.1,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":379.9,"restarts":29,"service":"research","state":"running","uptime_s":1234},{"commit":"1a80d4ccc6b8","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.0,"restarts":0,"service":"trader","state":"running","uptime_s":81047}],"cron":{"lab_ops":{"at":"2026-10-13T01:38:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T01:35:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-13T01:07:06+00:00","exit":0,"seconds":5.4}},"disk":{"data_gb":5.16,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T01:38:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"7e84b31447f6","bundle_pending":null,"lab_bundle":"7e84b31447f6","last_ok":"2026-10-13T01:38:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
