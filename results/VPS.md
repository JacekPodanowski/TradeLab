# VPS · 2026-10-20 09:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 40m · restarts 6 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 42m · restarts 11 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 16h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 7h · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 42m · restarts 6 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 43m · restarts 6 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 1h 42m · restarts 6 · CPU 104.9% · mem 883 MiB of 5632 MiB (16%)
- **trader** running (healthy) · up 20h 55m · restarts 0 · CPU 0.6% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.0 of 95.8 GB used

## Checkout
- main @ cda8fb6 (code 8c701c9) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 09:05 UTC (0m ago) · HEAD last moved 10-20 08:56 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8c701c9 · dashboard 8c701c9 · lab-api 8c701c9 · lab-sync 8c701c9 · research 8c701c9 · trader a21d698 · main's code 8c701c9

## Cron
- lab_ops: last 10-20 09:05 UTC (0m ago), exit 0, 1.7 s
- lab_watchdog: last 10-20 09:05 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-20 08:07 UTC (58m ago), exit 0, 3.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 09:05 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 09:04 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T09:06:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8c701c9","commit":"cda8fb6","head_moved":"2026-10-20T08:56:59+00:00","last_fetch":"2026-10-20T09:05:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8c701c9","dashboard":"8c701c9","lab-api":"8c701c9","lab-sync":"8c701c9","research":"8c701c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":72.0,"restarts":6,"service":"analyzer","state":"running","uptime_s":6014},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":146438},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":11,"service":"dashboard","state":"running","uptime_s":6136},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.0,"restarts":0,"service":"db","state":"running","uptime_s":146438},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":113379},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":6,"service":"lab-api","state":"running","uptime_s":6150},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":6187},{"commit":null,"cpu_pct":104.86,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":883.2,"restarts":6,"service":"research","state":"running","uptime_s":6166},{"commit":"a21d6984b525","cpu_pct":0.63,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.5,"restarts":0,"service":"trader","state":"running","uptime_s":75325}],"cron":{"lab_ops":{"at":"2026-10-20T09:05:03+00:00","exit":0,"seconds":1.7},"lab_watchdog":{"at":"2026-10-20T09:05:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-20T08:07:04+00:00","exit":0,"seconds":3.2}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T09:04:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T09:05:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
