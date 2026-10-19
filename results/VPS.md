# VPS · 2026-10-19 21:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 35m · restarts 3 · CPU 0.0% · mem 71 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 35m · restarts 8 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 20h 14m · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 4h 36m · restarts 3 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 36m · restarts 3 · CPU 0.0% · mem 111 MiB of 256 MiB (44%)
- **research** running · up 4h 35m · restarts 3 · CPU 15.2% · mem 308 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 9h 40m · restarts 0 · CPU 1.2% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 37e37cd (code a13e58e) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 21:50 UTC (0m ago) · HEAD last moved 10-19 21:42 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-19 21:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 21:50 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-19 21:07 UTC (43m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 21:50 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 8b6802273a13 · Lab 8b6802273a13 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 21:51 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T21:51:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a13e58e","commit":"37e37cd","head_moved":"2026-10-19T21:42:26+00:00","last_fetch":"2026-10-19T21:50:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":71.0,"restarts":3,"service":"analyzer","state":"running","uptime_s":16515},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":105938},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.4,"restarts":8,"service":"dashboard","state":"running","uptime_s":16546},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.8,"restarts":0,"service":"db","state":"running","uptime_s":105938},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":72878},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":3,"service":"lab-api","state":"running","uptime_s":16568},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.4,"restarts":3,"service":"lab-sync","state":"running","uptime_s":16597},{"commit":null,"cpu_pct":15.19,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":308.5,"restarts":3,"service":"research","state":"running","uptime_s":16552},{"commit":"a21d6984b525","cpu_pct":1.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.4,"restarts":0,"service":"trader","state":"running","uptime_s":34825}],"cron":{"lab_ops":{"at":"2026-10-19T21:50:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T21:50:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-19T21:07:02+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T21:51:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8b6802273a13","bundle_pending":null,"lab_bundle":"8b6802273a13","last_ok":"2026-10-19T21:50:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
