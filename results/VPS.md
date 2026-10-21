# VPS · 2026-10-21 02:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 3 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 20m · restarts 16 · CPU 0.2% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 10h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 4h 20m · restarts 0 · CPU 64.1% · mem 487 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 20m · restarts 3 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 4 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 19m · restarts 4 · CPU 0.0% · mem 162 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 12h 57m · restarts 0 · CPU 0.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.24 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.5 of 95.8 GB used

## Checkout
- main @ e06c258 (code d1b79a5) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-21 02:42 UTC (0m ago) · HEAD last moved 10-21 02:37 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 02:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 02:40 UTC (2m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-21 02:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 02:42 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 4ab467280185 · Lab 4ab467280185 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 02:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T02:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"d1b79a5","commit":"e06c258","head_moved":"2026-10-21T02:37:35+00:00","last_fetch":"2026-10-21T02:42:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":1033},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":209859},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":16,"service":"dashboard","state":"running","uptime_s":1228},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":209859},{"commit":null,"cpu_pct":64.12,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":487.3,"restarts":0,"service":"harvester","state":"running","uptime_s":15650},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":3,"service":"lab-api","state":"running","uptime_s":1244},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.4,"restarts":4,"service":"lab-sync","state":"running","uptime_s":1284},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":162.1,"restarts":4,"service":"research","state":"running","uptime_s":1182},{"commit":"a21d6984b525","cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":46644}],"cron":{"lab_ops":{"at":"2026-10-21T02:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T02:40:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-21T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.24,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T02:42:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4ab467280185","bundle_pending":null,"lab_bundle":"4ab467280185","last_ok":"2026-10-21T02:42:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
