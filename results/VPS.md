# VPS · 2026-10-13 04:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 40m · restarts 28 · CPU 0.0% · mem 358 MiB of 768 MiB (47%)
- **autoheal** running (healthy) · up 2d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 8h · restarts 0 · CPU 6.5% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 5h 6m · restarts 5 · CPU 3.2% · mem 581 MiB of 1024 MiB (57%)
- **lab-api** running (healthy) · up 2h 43m · restarts 22 · CPU 1.9% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 44m · restarts 28 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 2h 43m · restarts 29 · CPU 0.1% · mem 723 MiB of 5632 MiB (13%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 1.1% · mem 74 MiB of 256 MiB (29%)

## Disk
- data/: 5.18 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 8c76359 (code 3029cde) · behind main 0 (as of the last fetch) · 50 changed tracked file(s)
- last fetch 10-13 04:01 UTC (0m ago) · HEAD last moved 10-13 03:53 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 04:01 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 04:00 UTC (2m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-13 03:07 UTC (55m ago), exit 1, 1.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 04:01 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader f27f36353350 · Lab f27f36353350 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 04:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-13T04:02:03+00:00","checkout":{"behind":0,"branch":"main","changed":50,"code_commit":"3029cde","commit":"8c76359","head_moved":"2026-10-13T03:53:41+00:00","last_fetch":"2026-10-13T04:01:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":358.5,"restarts":28,"service":"analyzer","state":"running","uptime_s":9648},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":204253},{"commit":null,"cpu_pct":6.5,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.8,"restarts":0,"service":"db","state":"running","uptime_s":118239},{"commit":null,"cpu_pct":3.22,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":581.2,"restarts":5,"service":"harvester","state":"running","uptime_s":18370},{"commit":null,"cpu_pct":1.85,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":22,"service":"lab-api","state":"running","uptime_s":9832},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.0,"restarts":28,"service":"lab-sync","state":"running","uptime_s":9857},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":723.0,"restarts":29,"service":"research","state":"running","uptime_s":9814},{"commit":"1a80d4ccc6b8","cpu_pct":1.06,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.2,"restarts":0,"service":"trader","state":"running","uptime_s":89627}],"cron":{"lab_ops":{"at":"2026-10-13T04:01:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T04:00:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-13T03:07:02+00:00","exit":1,"seconds":1.8}},"disk":{"data_gb":5.18,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T04:01:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f27f36353350","bundle_pending":null,"lab_bundle":"f27f36353350","last_ok":"2026-10-13T04:01:58+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
