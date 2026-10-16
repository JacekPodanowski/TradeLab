# VPS · 2026-10-16 13:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 42m · restarts 3 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 18h · restarts 0 · CPU 7.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 18h · restarts 0 · CPU 9.2% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 38m · restarts 2 · CPU 7.7% · mem 457 MiB of 1024 MiB (45%)
- **lab-api** running (healthy) · up 1h 44m · restarts 3 · CPU 0.8% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 44m · restarts 3 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 1h 42m · restarts 3 · CPU 0.0% · mem 598 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 2h 16m · restarts 0 · CPU 6.6% · mem 165 MiB of 256 MiB (65%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ cab8d52 (code 2dfbc32) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 13:54 UTC (0m ago) · HEAD last moved 10-16 13:45 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 13:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 13:55 UTC (-1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-16 13:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 13:54 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 13:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T13:55:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2dfbc32","commit":"cab8d52","head_moved":"2026-10-16T13:45:52+00:00","last_fetch":"2026-10-16T13:54:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":3,"service":"analyzer","state":"running","uptime_s":6173},{"commit":null,"cpu_pct":6.97,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":499031},{"commit":null,"cpu_pct":9.24,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.0,"restarts":0,"service":"db","state":"running","uptime_s":413017},{"commit":null,"cpu_pct":7.66,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":457.1,"restarts":2,"service":"harvester","state":"running","uptime_s":2313},{"commit":null,"cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":3,"service":"lab-api","state":"running","uptime_s":6243},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.8,"restarts":3,"service":"lab-sync","state":"running","uptime_s":6245},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":598.3,"restarts":3,"service":"research","state":"running","uptime_s":6177},{"commit":"a21d6984b525","cpu_pct":6.64,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":165.4,"restarts":0,"service":"trader","state":"running","uptime_s":8175}],"cron":{"lab_ops":{"at":"2026-10-16T13:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T13:55:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-16T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T13:54:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T13:54:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
