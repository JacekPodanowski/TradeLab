# VPS · 2026-10-21 14:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20m · restarts 19 · CPU 0.4% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 22h · restarts 0 · CPU 4.2% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 25m · restarts 2 · CPU 3.4% · mem 397 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 21m · restarts 6 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 7 · CPU 0.0% · mem 91 MiB of 256 MiB (36%)
- **research** running · up 20m · restarts 7 · CPU 0.0% · mem 178 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 0.4% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ ab2464d (code 79582a7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 14:48 UTC (0m ago) · HEAD last moved 10-21 14:43 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 14:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 14:45 UTC (4m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-21 14:07 UTC (42m ago), exit 0, 0.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 14:48 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 14:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T14:49:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"79582a7","commit":"ab2464d","head_moved":"2026-10-21T14:43:55+00:00","last_fetch":"2026-10-21T14:48:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":1086},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":253420},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":19,"service":"dashboard","state":"running","uptime_s":1238},{"commit":null,"cpu_pct":4.17,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":253420},{"commit":null,"cpu_pct":3.43,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":397.0,"restarts":2,"service":"harvester","state":"running","uptime_s":1540},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":6,"service":"lab-api","state":"running","uptime_s":1260},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.9,"restarts":7,"service":"lab-sync","state":"running","uptime_s":1263},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":178.5,"restarts":7,"service":"research","state":"running","uptime_s":1222},{"commit":"a21d6984b525","cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.7,"restarts":0,"service":"trader","state":"running","uptime_s":90205}],"cron":{"lab_ops":{"at":"2026-10-21T14:48:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T14:45:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-21T14:07:02+00:00","exit":0,"seconds":0.5}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T14:48:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T14:48:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
