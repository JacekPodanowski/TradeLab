# VPS · 2026-10-20 13:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 23m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 21h · restarts 0 · CPU 2.6% · mem 9 MiB of 64 MiB (14%)
- **dashboard** running (healthy) · up 1h 27m · restarts 12 · CPU 0.3% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 21h · restarts 0 · CPU 4.9% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 1d 12h · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 27m · restarts 7 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 27m · restarts 7 · CPU 0.0% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 1h 26m · restarts 7 · CPU 0.0% · mem 231 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.5% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.1 of 95.8 GB used

## Checkout
- main @ 86081ea (code cd74bd8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 13:43 UTC (0m ago) · HEAD last moved 10-20 13:35 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer cd74bd8 · dashboard cd74bd8 · lab-api cd74bd8 · lab-sync cd74bd8 · research cd74bd8 · trader a21d698 · main's code cd74bd8

## Cron
- lab_ops: last 10-20 13:43 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-20 13:40 UTC (4m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-20 13:07 UTC (36m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 13:43 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 13:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T13:44:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"cd74bd8","commit":"86081ea","head_moved":"2026-10-20T13:35:39+00:00","last_fetch":"2026-10-20T13:43:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd74bd8","dashboard":"cd74bd8","lab-api":"cd74bd8","lab-sync":"cd74bd8","research":"cd74bd8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":7,"service":"analyzer","state":"running","uptime_s":4996},{"commit":null,"cpu_pct":2.65,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":9.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":163120},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":12,"service":"dashboard","state":"running","uptime_s":5228},{"commit":null,"cpu_pct":4.91,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.0,"restarts":0,"service":"db","state":"running","uptime_s":163120},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":130061},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":7,"service":"lab-api","state":"running","uptime_s":5239},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":104.3,"restarts":7,"service":"lab-sync","state":"running","uptime_s":5261},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":230.6,"restarts":7,"service":"research","state":"running","uptime_s":5178},{"commit":"a21d6984b525","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.7,"restarts":0,"service":"trader","state":"running","uptime_s":92007}],"cron":{"lab_ops":{"at":"2026-10-20T13:43:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-20T13:40:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-20T13:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T13:43:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T13:43:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
