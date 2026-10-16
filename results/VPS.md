# VPS · 2026-10-16 01:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 40m · restarts 8 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 6h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 47m · restarts 1 · CPU 216.5% · mem 313 MiB of 1024 MiB (31%)
- **lab-api** running (healthy) · up 42m · restarts 8 · CPU 45.6% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 42m · restarts 8 · CPU 0.0% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 41m · restarts 8 · CPU 135.4% · mem 1504 MiB of 5632 MiB (27%)
- **trader** running (healthy) · up 13h 53m · restarts 0 · CPU 1.7% · mem 87 MiB of 256 MiB (34%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 9333adc (code c6893e2) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-16 01:11 UTC (0m ago) · HEAD last moved 10-16 01:00 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer c6893e2 · dashboard 7d3ab9f · lab-api c6893e2 · lab-sync c6893e2 · research c6893e2 · trader a21d698 · main's code c6893e2

## Cron
- lab_ops: last 10-16 01:11 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-16 01:10 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-16 01:07 UTC (4m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 01:11 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 3a198f91d5cc · Lab 3a198f91d5cc · the same

## Research
- ON (default: default on) · queue 27 task(s), about 0.0 h · status 10-16 01:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T01:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"c6893e2","commit":"9333adc","head_moved":"2026-10-16T01:00:48+00:00","last_fetch":"2026-10-16T01:11:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c6893e2","dashboard":"7d3ab9f","lab-api":"c6893e2","lab-sync":"c6893e2","research":"c6893e2","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":8,"service":"analyzer","state":"running","uptime_s":2422},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":453252},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.2,"restarts":0,"service":"db","state":"running","uptime_s":367239},{"commit":null,"cpu_pct":216.5,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":313.4,"restarts":1,"service":"harvester","state":"running","uptime_s":6466},{"commit":null,"cpu_pct":45.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.8,"restarts":8,"service":"lab-api","state":"running","uptime_s":2549},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.4,"restarts":8,"service":"lab-sync","state":"running","uptime_s":2577},{"commit":null,"cpu_pct":135.38,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1504.3,"restarts":8,"service":"research","state":"running","uptime_s":2498},{"commit":"a21d6984b525","cpu_pct":1.74,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":87.4,"restarts":0,"service":"trader","state":"running","uptime_s":50033}],"cron":{"lab_ops":{"at":"2026-10-16T01:11:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-16T01:10:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-16T01:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":27,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T01:11:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3a198f91d5cc","bundle_pending":null,"lab_bundle":"3a198f91d5cc","last_ok":"2026-10-16T01:11:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
