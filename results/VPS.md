# VPS · 2026-10-16 13:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 9m · restarts 3 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 18h · restarts 0 · CPU 5.5% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 18h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 5m · restarts 2 · CPU 5.6% · mem 461 MiB of 1024 MiB (45%)
- **lab-api** running (healthy) · up 1h 11m · restarts 3 · CPU 57.9% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 11m · restarts 3 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 1h 9m · restarts 3 · CPU 112.0% · mem 1633 MiB of 4608 MiB (35%)
- **trader** running (healthy) · up 1h 43m · restarts 0 · CPU 0.3% · mem 167 MiB of 256 MiB (65%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ 44487e0 (code 2dfbc32) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 13:21 UTC (0m ago) · HEAD last moved 10-16 13:14 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 13:21 UTC (0m ago), exit 0, 1.8 s
- lab_watchdog: last 10-16 13:20 UTC (1m ago), exit 0, 4.9 s
- trader_autodeploy: last 10-16 13:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 13:21 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 62 task(s), about 0.0 h · status 10-16 13:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T13:22:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2dfbc32","commit":"44487e0","head_moved":"2026-10-16T13:14:13+00:00","last_fetch":"2026-10-16T13:21:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":3,"service":"analyzer","state":"running","uptime_s":4193},{"commit":null,"cpu_pct":5.47,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":497051},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.0,"restarts":0,"service":"db","state":"running","uptime_s":411038},{"commit":null,"cpu_pct":5.61,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":461.4,"restarts":2,"service":"harvester","state":"running","uptime_s":333},{"commit":null,"cpu_pct":57.86,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":3,"service":"lab-api","state":"running","uptime_s":4263},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.9,"restarts":3,"service":"lab-sync","state":"running","uptime_s":4265},{"commit":null,"cpu_pct":111.95,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1633.3,"restarts":3,"service":"research","state":"running","uptime_s":4197},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":167.1,"restarts":0,"service":"trader","state":"running","uptime_s":6196}],"cron":{"lab_ops":{"at":"2026-10-16T13:21:03+00:00","exit":0,"seconds":1.8},"lab_watchdog":{"at":"2026-10-16T13:20:06+00:00","exit":0,"seconds":4.9},"trader_autodeploy":{"at":"2026-10-16T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":62,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T13:21:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T13:21:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
