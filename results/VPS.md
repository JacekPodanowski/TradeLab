# VPS · 2026-10-13 03:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 29m · restarts 28 · CPU 0.0% · mem 358 MiB of 768 MiB (47%)
- **autoheal** running (healthy) · up 2d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 8h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 4h 55m · restarts 5 · CPU 3.1% · mem 533 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 2h 32m · restarts 22 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 33m · restarts 28 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 2h 32m · restarts 29 · CPU 0.1% · mem 1069 MiB of 5632 MiB (19%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.4% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 5.18 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 339c456 (code 3029cde) · behind main 0 (as of the last fetch) · 27 changed tracked file(s)
- last fetch 10-13 03:50 UTC (0m ago) · HEAD last moved 10-13 03:38 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 03:50 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-13 03:50 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-13 03:07 UTC (44m ago), exit 1, 1.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 03:50 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader f27f36353350 · Lab f27f36353350 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 03:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T03:51:03+00:00","checkout":{"behind":0,"branch":"main","changed":27,"code_commit":"3029cde","commit":"339c456","head_moved":"2026-10-13T03:38:07+00:00","last_fetch":"2026-10-13T03:50:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":358.5,"restarts":28,"service":"analyzer","state":"running","uptime_s":8988},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":203593},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.8,"restarts":0,"service":"db","state":"running","uptime_s":117579},{"commit":null,"cpu_pct":3.07,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":532.6,"restarts":5,"service":"harvester","state":"running","uptime_s":17710},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":9172},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.6,"restarts":28,"service":"lab-sync","state":"running","uptime_s":9197},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1069.1,"restarts":29,"service":"research","state":"running","uptime_s":9154},{"commit":"1a80d4ccc6b8","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.3,"restarts":0,"service":"trader","state":"running","uptime_s":88967}],"cron":{"lab_ops":{"at":"2026-10-13T03:50:01+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-13T03:50:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-13T03:07:02+00:00","exit":1,"seconds":1.8}},"disk":{"data_gb":5.18,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T03:50:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f27f36353350","bundle_pending":null,"lab_bundle":"f27f36353350","last_ok":"2026-10-13T03:50:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
