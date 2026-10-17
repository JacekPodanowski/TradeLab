# VPS · 2026-10-17 08:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 57m · restarts 6 · CPU 0.0% · mem 73 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 13h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 13h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 55m · restarts 3 · CPU 7.9% · mem 384 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 2h 0m · restarts 6 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 0m · restarts 6 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 1h 58m · restarts 6 · CPU 167.6% · mem 2102 MiB of 4608 MiB (46%)
- **trader** running (healthy) · up 20h 44m · restarts 0 · CPU 1.3% · mem 201 MiB of 256 MiB (78%)

## Disk
- data/: 5.89 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 3e96c3c (code eae3e96) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-17 08:22 UTC (0m ago) · HEAD last moved 10-17 08:12 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 08:22 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-17 08:20 UTC (2m ago), exit 0, 5.0 s
- trader_autodeploy: last 10-17 08:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 08:22 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 5bea16fd942b · Lab 5bea16fd942b · the same

## Research
- ON (default: default on) · queue 376 task(s), about 0.1 h · status 10-17 08:23 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T08:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"eae3e96","commit":"3e96c3c","head_moved":"2026-10-17T08:12:55+00:00","last_fetch":"2026-10-17T08:22:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.8,"restarts":6,"service":"analyzer","state":"running","uptime_s":7033},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":565512},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.0,"restarts":0,"service":"db","state":"running","uptime_s":479499},{"commit":null,"cpu_pct":7.87,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":383.6,"restarts":3,"service":"harvester","state":"running","uptime_s":6900},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.7,"restarts":6,"service":"lab-api","state":"running","uptime_s":7204},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.4,"restarts":6,"service":"lab-sync","state":"running","uptime_s":7206},{"commit":null,"cpu_pct":167.57,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2102.3,"restarts":6,"service":"research","state":"running","uptime_s":7133},{"commit":"a21d6984b525","cpu_pct":1.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":200.7,"restarts":0,"service":"trader","state":"running","uptime_s":74657}],"cron":{"lab_ops":{"at":"2026-10-17T08:22:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-17T08:20:06+00:00","exit":0,"seconds":5.0},"trader_autodeploy":{"at":"2026-10-17T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.89,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":376,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T08:23:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5bea16fd942b","bundle_pending":null,"lab_bundle":"5bea16fd942b","last_ok":"2026-10-17T08:22:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
