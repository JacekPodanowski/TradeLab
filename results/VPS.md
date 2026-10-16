# VPS · 2026-10-16 10:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 58m · restarts 10 · CPU 0.0% · mem 399 MiB of 1536 MiB (26%)
- **autoheal** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 15h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 20m · restarts 0 · CPU 14.2% · mem 394 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 4h 1m · restarts 10 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 2m · restarts 10 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 4h 1m · restarts 10 · CPU 38.4% · mem 444 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 23h 17m · restarts 0 · CPU 0.5% · mem 133 MiB of 256 MiB (52%)

## Disk
- data/: 5.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 02400c1 (code a0df5c9) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-16 10:35 UTC (0m ago) · HEAD last moved 10-16 10:30 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer a0df5c9 · dashboard 7d3ab9f · lab-api a0df5c9 · lab-sync a0df5c9 · research a0df5c9 · trader a21d698 · main's code a0df5c9

## Cron
- lab_ops: last 10-16 10:35 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 10:35 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-16 10:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 10:35 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 79c5592437fe · Lab 79c5592437fe · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 10:35 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T10:36:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a0df5c9","commit":"02400c1","head_moved":"2026-10-16T10:30:25+00:00","last_fetch":"2026-10-16T10:35:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a0df5c9","dashboard":"7d3ab9f","lab-api":"a0df5c9","lab-sync":"a0df5c9","research":"a0df5c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":399.1,"restarts":10,"service":"analyzer","state":"running","uptime_s":14334},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":487092},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":401079},{"commit":null,"cpu_pct":14.17,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":393.5,"restarts":0,"service":"harvester","state":"running","uptime_s":1245},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":14515},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.2,"restarts":10,"service":"lab-sync","state":"running","uptime_s":14569},{"commit":null,"cpu_pct":38.41,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":443.9,"restarts":10,"service":"research","state":"running","uptime_s":14480},{"commit":"a21d6984b525","cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":132.8,"restarts":0,"service":"trader","state":"running","uptime_s":83873}],"cron":{"lab_ops":{"at":"2026-10-16T10:35:03+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T10:35:04+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-16T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T10:35:34+00:00"},"trader":{"broker_connected":true,"bundle_applied":"79c5592437fe","bundle_pending":null,"lab_bundle":"79c5592437fe","last_ok":"2026-10-16T10:35:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
