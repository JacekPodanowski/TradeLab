# VPS · 2026-10-15 12:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17m · restarts 3 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 17h · restarts 0 · CPU 4.6% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (10%)
- **harvester** running · up 29m · restarts 1 · CPU 6.1% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 0m · restarts 4 · CPU 0.3% · mem 59 MiB of 256 MiB (23%)
- **lab-sync** running · up 0m · restarts 4 · CPU 0.0% · mem 68 MiB of 256 MiB (26%)
- **research** running · up 21m · restarts 3 · CPU 112.5% · mem 1436 MiB of 5632 MiB (25%)
- **trader** running (healthy) · up 1h 35m · restarts 0 · CPU 0.3% · mem 86 MiB of 256 MiB (33%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 7d0a998 (code 783ea7b) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-15 12:54 UTC (0m ago) · HEAD last moved 10-15 12:53 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 84250c0 · dashboard 7d3ab9f · lab-api 783ea7b · lab-sync 783ea7b · research 84250c0 · trader a21d698 · main's code 783ea7b

## Cron
- lab_ops: last 10-15 12:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 12:50 UTC (4m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-15 12:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 12:53 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9474f3ab7a8e · Lab d0fea9141bab · **DIFFERENT**

## Research
- ON (default: default on) · queue 965 task(s), about 0.4 h · status 10-15 12:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T12:54:07+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"783ea7b","commit":"7d0a998","head_moved":"2026-10-15T12:53:36+00:00","last_fetch":"2026-10-15T12:54:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"84250c0","dashboard":"7d3ab9f","lab-api":"783ea7b","lab-sync":"783ea7b","research":"84250c0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":3,"service":"analyzer","state":"running","uptime_s":1052},{"commit":null,"cpu_pct":4.56,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":408976},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.4,"restarts":0,"service":"db","state":"running","uptime_s":322963},{"commit":null,"cpu_pct":6.07,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.3,"restarts":1,"service":"harvester","state":"running","uptime_s":1757},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.9,"restarts":4,"service":"lab-api","state":"running","uptime_s":35},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":67.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":39},{"commit":null,"cpu_pct":112.51,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1435.6,"restarts":3,"service":"research","state":"running","uptime_s":1297},{"commit":"a21d6984b525","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.7,"restarts":0,"service":"trader","state":"running","uptime_s":5757}],"cron":{"lab_ops":{"at":"2026-10-15T12:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T12:50:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-15T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.4,"queue_tasks":965,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T12:54:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9474f3ab7a8e","bundle_pending":null,"lab_bundle":"d0fea9141bab","last_ok":"2026-10-15T12:53:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
