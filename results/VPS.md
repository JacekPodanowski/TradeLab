# VPS · 2026-10-17 11:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 37m · restarts 6 · CPU 0.0% · mem 73 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 32m · restarts 5 · CPU 1.5% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 4h 40m · restarts 6 · CPU 0.2% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 40m · restarts 6 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 4h 38m · restarts 6 · CPU 379.6% · mem 2080 MiB of 4608 MiB (45%)
- **trader** running (healthy) · up 23h 24m · restarts 0 · CPU 0.2% · mem 200 MiB of 256 MiB (78%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ b5fe8da (code eae3e96) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 11:02 UTC (0m ago) · HEAD last moved 10-17 10:50 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 11:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 11:00 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-17 10:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 11:02 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader a4683cb7e1d5 · Lab a4683cb7e1d5 · the same

## Research
- ON (default: default on) · queue 95 task(s), about 0.0 h · status 10-17 11:03 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T11:03:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"eae3e96","commit":"b5fe8da","head_moved":"2026-10-17T10:50:50+00:00","last_fetch":"2026-10-17T11:02:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.8,"restarts":6,"service":"analyzer","state":"running","uptime_s":16633},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":575112},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.0,"restarts":0,"service":"db","state":"running","uptime_s":489099},{"commit":null,"cpu_pct":1.52,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.8,"restarts":5,"service":"harvester","state":"running","uptime_s":1972},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":6,"service":"lab-api","state":"running","uptime_s":16804},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.9,"restarts":6,"service":"lab-sync","state":"running","uptime_s":16806},{"commit":null,"cpu_pct":379.63,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2079.7,"restarts":6,"service":"research","state":"running","uptime_s":16733},{"commit":"a21d6984b525","cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":199.7,"restarts":0,"service":"trader","state":"running","uptime_s":84257}],"cron":{"lab_ops":{"at":"2026-10-17T11:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T11:00:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-17T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":95,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T11:03:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4683cb7e1d5","bundle_pending":null,"lab_bundle":"a4683cb7e1d5","last_ok":"2026-10-17T11:02:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
