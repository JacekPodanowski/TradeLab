# VPS · 2026-10-20 11:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 17m · restarts 6 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 19m · restarts 11 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 19h · restarts 0 · CPU 2.6% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 1d 10h · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 4h 19m · restarts 6 · CPU 37.1% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 20m · restarts 6 · CPU 0.0% · mem 114 MiB of 256 MiB (44%)
- **research** running · up 4h 19m · restarts 6 · CPU 0.0% · mem 258 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 23h 32m · restarts 0 · CPU 0.5% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.1 of 95.8 GB used

## Checkout
- main @ 861f1cd (code 8c701c9) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 11:42 UTC (0m ago) · HEAD last moved 10-20 11:34 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 8c701c9 · dashboard 8c701c9 · lab-api 8c701c9 · lab-sync 8c701c9 · research 8c701c9 · trader a21d698 · main's code 8c701c9

## Cron
- lab_ops: last 10-20 11:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 11:40 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-20 11:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 11:42 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 11:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T11:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8c701c9","commit":"861f1cd","head_moved":"2026-10-20T11:34:12+00:00","last_fetch":"2026-10-20T11:42:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8c701c9","dashboard":"8c701c9","lab-api":"8c701c9","lab-sync":"8c701c9","research":"8c701c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":72.0,"restarts":6,"service":"analyzer","state":"running","uptime_s":15435},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":155859},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":11,"service":"dashboard","state":"running","uptime_s":15557},{"commit":null,"cpu_pct":2.58,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.1,"restarts":0,"service":"db","state":"running","uptime_s":155859},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":122799},{"commit":null,"cpu_pct":37.12,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.8,"restarts":6,"service":"lab-api","state":"running","uptime_s":15571},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.9,"restarts":6,"service":"lab-sync","state":"running","uptime_s":15608},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":258.3,"restarts":6,"service":"research","state":"running","uptime_s":15587},{"commit":"a21d6984b525","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.8,"restarts":0,"service":"trader","state":"running","uptime_s":84746}],"cron":{"lab_ops":{"at":"2026-10-20T11:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T11:40:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-20T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T11:42:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T11:42:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
