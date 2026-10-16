# VPS · 2026-10-16 16:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 16m · restarts 3 · CPU 0.0% · mem 121 MiB of 1536 MiB (8%)
- **autoheal** running (healthy) · up 5d 21h · restarts 0 · CPU 9.8% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 21h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 2h 12m · restarts 3 · CPU 7.1% · mem 530 MiB of 1024 MiB (52%)
- **lab-api** running (healthy) · up 4h 18m · restarts 3 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 18m · restarts 3 · CPU 0.0% · mem 101 MiB of 256 MiB (39%)
- **research** running · up 4h 16m · restarts 3 · CPU 0.1% · mem 600 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 4h 50m · restarts 0 · CPU 2.6% · mem 163 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ dad1d54 (code 2dfbc32) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 16:28 UTC (0m ago) · HEAD last moved 10-16 16:23 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 16:28 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-16 16:25 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-16 16:07 UTC (22m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 16:28 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 16:29 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T16:29:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2dfbc32","commit":"dad1d54","head_moved":"2026-10-16T16:23:35+00:00","last_fetch":"2026-10-16T16:28:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":121.4,"restarts":3,"service":"analyzer","state":"running","uptime_s":15413},{"commit":null,"cpu_pct":9.75,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":508270},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":422257},{"commit":null,"cpu_pct":7.07,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":529.9,"restarts":3,"service":"harvester","state":"running","uptime_s":7949},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":3,"service":"lab-api","state":"running","uptime_s":15482},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.9,"restarts":3,"service":"lab-sync","state":"running","uptime_s":15485},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":599.6,"restarts":3,"service":"research","state":"running","uptime_s":15417},{"commit":"a21d6984b525","cpu_pct":2.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":163.0,"restarts":0,"service":"trader","state":"running","uptime_s":17415}],"cron":{"lab_ops":{"at":"2026-10-16T16:28:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-16T16:25:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-16T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T16:29:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T16:28:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
