# VPS · 2026-10-16 12:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 1 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 16h · restarts 0 · CPU 12.2% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 4d 16h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 44m · restarts 1 · CPU 4.1% · mem 383 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 10m · restarts 1 · CPU 1.0% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 1 · CPU 140.9% · mem 78 MiB of 256 MiB (30%)
- **research** running · up 9m · restarts 1 · CPU 169.2% · mem 1243 MiB of 4608 MiB (27%)
- **trader** running (healthy) · up 21m · restarts 0 · CPU 146.3% · mem 82 MiB of 256 MiB (32%)

## Disk
- data/: 5.71 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 806ea34 (code d215b5c) · behind main 0 (as of the last fetch) · 16 changed tracked file(s)
- last fetch 10-16 11:59 UTC (1m ago) · HEAD last moved 10-16 11:53 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer d215b5c · dashboard 7d3ab9f · lab-api d215b5c · lab-sync d215b5c · research d215b5c · trader a21d698 · main's code d215b5c

## Cron
- lab_ops: last 10-16 11:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 12:00 UTC (0m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-16 11:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 12:00 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 3897434a0547 · Lab 3897434a0547 · the same

## Research
- ON (default: default on) · queue 234 task(s), about 0.1 h · status 10-16 11:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T12:00:03+00:00","checkout":{"behind":0,"branch":"main","changed":16,"code_commit":"d215b5c","commit":"806ea34","head_moved":"2026-10-16T11:53:45+00:00","last_fetch":"2026-10-16T11:59:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d215b5c","dashboard":"7d3ab9f","lab-api":"d215b5c","lab-sync":"d215b5c","research":"d215b5c","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":1,"service":"analyzer","state":"running","uptime_s":483},{"commit":null,"cpu_pct":12.24,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":492133},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.1,"restarts":0,"service":"db","state":"running","uptime_s":406119},{"commit":null,"cpu_pct":4.1,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":383.3,"restarts":1,"service":"harvester","state":"running","uptime_s":2682},{"commit":null,"cpu_pct":1.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":1,"service":"lab-api","state":"running","uptime_s":613},{"commit":null,"cpu_pct":140.87,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":77.9,"restarts":1,"service":"lab-sync","state":"running","uptime_s":637},{"commit":null,"cpu_pct":169.19,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1243.1,"restarts":1,"service":"research","state":"running","uptime_s":561},{"commit":"a21d6984b525","cpu_pct":146.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":82.2,"restarts":0,"service":"trader","state":"running","uptime_s":1277}],"cron":{"lab_ops":{"at":"2026-10-16T11:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T12:00:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-16T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.71,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":234,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T11:59:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3897434a0547","bundle_pending":null,"lab_bundle":"3897434a0547","last_ok":"2026-10-16T12:00:00+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
