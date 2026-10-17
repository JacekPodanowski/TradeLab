# VPS · 2026-10-17 04:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 32m · restarts 5 · CPU 0.0% · mem 70 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 8h · restarts 0 · CPU 4.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 8h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 3h 47m · restarts 1 · CPU 2.9% · mem 432 MiB of 1024 MiB (42%)
- **lab-api** running (healthy) · up 2h 33m · restarts 5 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 33m · restarts 5 · CPU 0.0% · mem 88 MiB of 256 MiB (34%)
- **research** running · up 2h 32m · restarts 5 · CPU 530.9% · mem 2322 MiB of 4608 MiB (50%)
- **trader** running (healthy) · up 16h 24m · restarts 0 · CPU 0.3% · mem 208 MiB of 256 MiB (81%)

## Disk
- data/: 5.89 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ d8a640a (code 3d1c81f) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-17 04:02 UTC (0m ago) · HEAD last moved 10-17 03:51 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 3d1c81f · dashboard 7d3ab9f · lab-api 3d1c81f · lab-sync 3d1c81f · research 3d1c81f · trader a21d698 · main's code 3d1c81f

## Cron
- lab_ops: last 10-17 04:02 UTC (0m ago), exit 0, 0.9 s
- lab_watchdog: last 10-17 04:00 UTC (2m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-17 03:07 UTC (55m ago), exit 0, 3.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 04:03 UTC (-1m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 451b05ff0ba5 · Lab 451b05ff0ba5 · the same

## Research
- ON (default: default on) · queue 20 task(s), about 0.0 h · status 10-17 04:03 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T04:03:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"3d1c81f","commit":"d8a640a","head_moved":"2026-10-17T03:51:33+00:00","last_fetch":"2026-10-17T04:02:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3d1c81f","dashboard":"7d3ab9f","lab-api":"3d1c81f","lab-sync":"3d1c81f","research":"3d1c81f","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":70.0,"restarts":5,"service":"analyzer","state":"running","uptime_s":9130},{"commit":null,"cpu_pct":3.97,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":549911},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.9,"restarts":0,"service":"db","state":"running","uptime_s":463897},{"commit":null,"cpu_pct":2.9,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":432.1,"restarts":1,"service":"harvester","state":"running","uptime_s":13664},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":9195},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":88.0,"restarts":5,"service":"lab-sync","state":"running","uptime_s":9212},{"commit":null,"cpu_pct":530.85,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2322.4,"restarts":5,"service":"research","state":"running","uptime_s":9157},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":208.3,"restarts":0,"service":"trader","state":"running","uptime_s":59055}],"cron":{"lab_ops":{"at":"2026-10-17T04:02:03+00:00","exit":0,"seconds":0.9},"lab_watchdog":{"at":"2026-10-17T04:00:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-17T03:07:04+00:00","exit":0,"seconds":3.1}},"disk":{"data_gb":5.89,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":20,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T04:03:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"451b05ff0ba5","bundle_pending":null,"lab_bundle":"451b05ff0ba5","last_ok":"2026-10-17T04:03:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
