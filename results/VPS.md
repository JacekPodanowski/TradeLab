# VPS · 2026-10-17 11:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 7 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 16h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 16h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 57m · restarts 5 · CPU 20.8% · mem 381 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 10m · restarts 7 · CPU 41.7% · mem 74 MiB of 256 MiB (29%)
- **lab-sync** running · up 10m · restarts 7 · CPU 0.0% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 9m · restarts 7 · CPU 426.8% · mem 1976 MiB of 4608 MiB (43%)
- **trader** running (healthy) · up 23h 49m · restarts 0 · CPU 4.4% · mem 202 MiB of 256 MiB (79%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 6129faf (code 93ccc8d) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-17 11:27 UTC (0m ago) · HEAD last moved 10-17 11:17 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 93ccc8d · dashboard 7d3ab9f · lab-api 93ccc8d · lab-sync 93ccc8d · research 93ccc8d · trader a21d698 · main's code 93ccc8d

## Cron
- lab_ops: last 10-17 11:27 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 11:25 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-17 11:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 11:27 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 630d92ba07f0 · Lab 630d92ba07f0 · the same

## Research
- ON (default: default on) · queue 64 task(s), about 0.0 h · status 10-17 11:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T11:28:02+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"93ccc8d","commit":"6129faf","head_moved":"2026-10-17T11:17:26+00:00","last_fetch":"2026-10-17T11:27:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"93ccc8d","dashboard":"7d3ab9f","lab-api":"93ccc8d","lab-sync":"93ccc8d","research":"93ccc8d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":7,"service":"analyzer","state":"running","uptime_s":434},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":576612},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.7,"restarts":0,"service":"db","state":"running","uptime_s":490599},{"commit":null,"cpu_pct":20.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":380.8,"restarts":5,"service":"harvester","state":"running","uptime_s":3471},{"commit":null,"cpu_pct":41.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":645},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.7,"restarts":7,"service":"lab-sync","state":"running","uptime_s":646},{"commit":null,"cpu_pct":426.77,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1976.3,"restarts":7,"service":"research","state":"running","uptime_s":591},{"commit":"a21d6984b525","cpu_pct":4.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":201.7,"restarts":0,"service":"trader","state":"running","uptime_s":85757}],"cron":{"lab_ops":{"at":"2026-10-17T11:27:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T11:25:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-17T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":64,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T11:28:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"630d92ba07f0","bundle_pending":null,"lab_bundle":"630d92ba07f0","last_ok":"2026-10-17T11:27:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
