# VPS · 2026-10-21 22:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 23m · restarts 8 · CPU 0.0% · mem 158 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 23m · restarts 21 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 6h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 30m · restarts 6 · CPU 2.0% · mem 400 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 4h 23m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 23m · restarts 9 · CPU 0.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 4h 22m · restarts 9 · CPU 100.7% · mem 284 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1d 9h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 9f871e7 (code b296461) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 22:53 UTC (0m ago) · HEAD last moved 10-21 22:42 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-21 22:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 22:50 UTC (3m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-21 22:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 22:53 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 22:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T22:54:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b296461","commit":"9f871e7","head_moved":"2026-10-21T22:42:29+00:00","last_fetch":"2026-10-21T22:53:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":158.2,"restarts":8,"service":"analyzer","state":"running","uptime_s":15791},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":282519},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":21,"service":"dashboard","state":"running","uptime_s":15805},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":282519},{"commit":null,"cpu_pct":1.99,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":400.1,"restarts":6,"service":"harvester","state":"running","uptime_s":1821},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":15821},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.7,"restarts":9,"service":"lab-sync","state":"running","uptime_s":15831},{"commit":null,"cpu_pct":100.73,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":284.2,"restarts":9,"service":"research","state":"running","uptime_s":15740},{"commit":"a21d6984b525","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.8,"restarts":0,"service":"trader","state":"running","uptime_s":119303}],"cron":{"lab_ops":{"at":"2026-10-21T22:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T22:50:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-21T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T22:53:34+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T22:53:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
