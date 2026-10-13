# VPS · 2026-10-13 03:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 56m · restarts 28 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 8h · restarts 0 · CPU 8.6% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 4h 22m · restarts 5 · CPU 0.0% · mem 19 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 1h 59m · restarts 22 · CPU 0.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 0m · restarts 28 · CPU 0.0% · mem 92 MiB of 256 MiB (36%)
- **research** running · up 1h 59m · restarts 29 · CPU 0.0% · mem 208 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.5% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 5.18 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ a0348f4 (code 3029cde) · behind main 0 (as of the last fetch) · 25 changed tracked file(s)
- last fetch 10-13 03:17 UTC (0m ago) · HEAD last moved 10-13 03:07 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 03:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 03:15 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-13 03:07 UTC (11m ago), exit 1, 1.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 03:17 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader f27f36353350 · Lab f27f36353350 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 03:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T03:18:04+00:00","checkout":{"behind":0,"branch":"main","changed":25,"code_commit":"3029cde","commit":"a0348f4","head_moved":"2026-10-13T03:07:00+00:00","last_fetch":"2026-10-13T03:17:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":28,"service":"analyzer","state":"running","uptime_s":7009},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":201614},{"commit":null,"cpu_pct":8.56,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.2,"restarts":0,"service":"db","state":"running","uptime_s":115600},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":18.7,"restarts":5,"service":"harvester","state":"running","uptime_s":15731},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":7193},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":91.6,"restarts":28,"service":"lab-sync","state":"running","uptime_s":7218},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":208.4,"restarts":29,"service":"research","state":"running","uptime_s":7175},{"commit":"1a80d4ccc6b8","cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.2,"restarts":0,"service":"trader","state":"running","uptime_s":86988}],"cron":{"lab_ops":{"at":"2026-10-13T03:17:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T03:15:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-13T03:07:02+00:00","exit":1,"seconds":1.8}},"disk":{"data_gb":5.18,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T03:17:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f27f36353350","bundle_pending":null,"lab_bundle":"f27f36353350","last_ok":"2026-10-13T03:17:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
