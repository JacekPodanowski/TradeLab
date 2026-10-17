# VPS · 2026-10-17 03:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 59m · restarts 5 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 3h 14m · restarts 1 · CPU 1.9% · mem 482 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 2h 0m · restarts 5 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 0m · restarts 5 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 1h 59m · restarts 5 · CPU 337.7% · mem 2996 MiB of 4608 MiB (65%)
- **trader** running (healthy) · up 15h 51m · restarts 0 · CPU 6.1% · mem 194 MiB of 256 MiB (76%)

## Disk
- data/: 5.81 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ 4dbe21f (code 3d1c81f) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 03:29 UTC (0m ago) · HEAD last moved 10-17 03:20 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 03:29 UTC (0m ago), exit 0, 1.6 s
- lab_watchdog: last 10-17 03:30 UTC (0m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-17 03:07 UTC (22m ago), exit 0, 3.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 03:29 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 451b05ff0ba5 · Lab 451b05ff0ba5 · the same

## Research
- ON (default: default on) · queue 69 task(s), about 0.1 h · status 10-17 03:30 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T03:30:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"3d1c81f","commit":"4dbe21f","head_moved":"2026-10-17T03:20:12+00:00","last_fetch":"2026-10-17T03:29:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":7151},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":547931},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":461918},{"commit":null,"cpu_pct":1.95,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":482.1,"restarts":1,"service":"harvester","state":"running","uptime_s":11685},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":7216},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.7,"restarts":5,"service":"lab-sync","state":"running","uptime_s":7232},{"commit":null,"cpu_pct":337.67,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2996.2,"restarts":5,"service":"research","state":"running","uptime_s":7178},{"commit":"a21d6984b525","cpu_pct":6.13,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":194.1,"restarts":0,"service":"trader","state":"running","uptime_s":57076}],"cron":{"lab_ops":{"at":"2026-10-17T03:29:03+00:00","exit":0,"seconds":1.6},"lab_watchdog":{"at":"2026-10-17T03:30:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-17T03:07:04+00:00","exit":0,"seconds":3.1}},"disk":{"data_gb":5.81,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":69,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T03:30:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"451b05ff0ba5","bundle_pending":null,"lab_bundle":"451b05ff0ba5","last_ok":"2026-10-17T03:29:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
