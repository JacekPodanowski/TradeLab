# VPS · 2026-10-17 01:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 50m · restarts 4 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 6h · restarts 0 · CPU 3.2% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 6h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 5m · restarts 1 · CPU 1.6% · mem 468 MiB of 1024 MiB (46%)
- **lab-api** running (healthy) · up 54m · restarts 4 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 54m · restarts 4 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 53m · restarts 4 · CPU 307.1% · mem 1554 MiB of 4608 MiB (34%)
- **trader** running (healthy) · up 13h 42m · restarts 0 · CPU 6.8% · mem 176 MiB of 256 MiB (69%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ 1b65108 (code ca6dac8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 01:20 UTC (0m ago) · HEAD last moved 10-17 01:13 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer ca6dac8 · dashboard 7d3ab9f · lab-api ca6dac8 · lab-sync ca6dac8 · research ca6dac8 · trader a21d698 · main's code ca6dac8

## Cron
- lab_ops: last 10-17 01:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 01:20 UTC (0m ago), exit 0, 6.4 s
- trader_autodeploy: last 10-17 01:07 UTC (13m ago), exit 0, 3.7 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 01:20 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 8be2f64ed086 · Lab 8be2f64ed086 · the same

## Research
- ON (default: default on) · queue 356 task(s), about 0.2 h · status 10-17 01:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T01:21:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"ca6dac8","commit":"1b65108","head_moved":"2026-10-17T01:13:39+00:00","last_fetch":"2026-10-17T01:20:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ca6dac8","dashboard":"7d3ab9f","lab-api":"ca6dac8","lab-sync":"ca6dac8","research":"ca6dac8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":3014},{"commit":null,"cpu_pct":3.24,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":540191},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.4,"restarts":0,"service":"db","state":"running","uptime_s":454178},{"commit":null,"cpu_pct":1.59,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":468.1,"restarts":1,"service":"harvester","state":"running","uptime_s":3945},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":3263},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":99.0,"restarts":4,"service":"lab-sync","state":"running","uptime_s":3288},{"commit":null,"cpu_pct":307.09,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1554.4,"restarts":4,"service":"research","state":"running","uptime_s":3214},{"commit":"a21d6984b525","cpu_pct":6.76,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":175.8,"restarts":0,"service":"trader","state":"running","uptime_s":49336}],"cron":{"lab_ops":{"at":"2026-10-17T01:20:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T01:20:08+00:00","exit":0,"seconds":6.4},"trader_autodeploy":{"at":"2026-10-17T01:07:05+00:00","exit":0,"seconds":3.7}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":356,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T01:21:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8be2f64ed086","bundle_pending":null,"lab_bundle":"8be2f64ed086","last_ok":"2026-10-17T01:20:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
