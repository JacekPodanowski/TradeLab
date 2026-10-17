# VPS · 2026-10-17 06:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 47m · restarts 5 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 51m · restarts 2 · CPU 1.6% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 4h 48m · restarts 5 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 48m · restarts 5 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 4h 47m · restarts 5 · CPU 330.5% · mem 2841 MiB of 4608 MiB (62%)
- **trader** running (healthy) · up 18h 39m · restarts 0 · CPU 0.4% · mem 210 MiB of 256 MiB (82%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 4b26e41 (code 3d1c81f) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 06:17 UTC (0m ago) · HEAD last moved 10-17 06:12 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 06:17 UTC (1m ago), exit 0, 0.7 s
- lab_watchdog: last 10-17 06:15 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-17 06:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 06:17 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 451b05ff0ba5 · Lab 451b05ff0ba5 · the same

## Research
- ON (default: default on) · queue 60 task(s), about 0.0 h · status 10-17 06:18 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T06:18:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"3d1c81f","commit":"4b26e41","head_moved":"2026-10-17T06:12:30+00:00","last_fetch":"2026-10-17T06:17:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":69.9,"restarts":5,"service":"analyzer","state":"running","uptime_s":17231},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":558012},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":471999},{"commit":null,"cpu_pct":1.58,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.7,"restarts":2,"service":"harvester","state":"running","uptime_s":6664},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":17297},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.1,"restarts":5,"service":"lab-sync","state":"running","uptime_s":17313},{"commit":null,"cpu_pct":330.46,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2840.6,"restarts":5,"service":"research","state":"running","uptime_s":17258},{"commit":"a21d6984b525","cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":210.4,"restarts":0,"service":"trader","state":"running","uptime_s":67157}],"cron":{"lab_ops":{"at":"2026-10-17T06:17:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-17T06:15:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-17T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":60,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T06:18:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"451b05ff0ba5","bundle_pending":null,"lab_bundle":"451b05ff0ba5","last_ok":"2026-10-17T06:17:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
