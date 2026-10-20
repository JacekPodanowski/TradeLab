# VPS · 2026-10-20 08:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 7m · restarts 6 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 9m · restarts 11 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 1d 16h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 6h · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 9m · restarts 6 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 10m · restarts 6 · CPU 0.1% · mem 106 MiB of 256 MiB (42%)
- **research** running · up 1h 9m · restarts 6 · CPU 0.1% · mem 202 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 20h 22m · restarts 0 · CPU 0.5% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.0 of 95.8 GB used

## Checkout
- main @ 8cbeba4 (code 8c701c9) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 08:32 UTC (0m ago) · HEAD last moved 10-20 08:25 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8c701c9 · dashboard 8c701c9 · lab-api 8c701c9 · lab-sync 8c701c9 · research 8c701c9 · trader a21d698 · main's code 8c701c9

## Cron
- lab_ops: last 10-20 08:32 UTC (1m ago), exit 0, 1.3 s
- lab_watchdog: last 10-20 08:30 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-20 08:07 UTC (25m ago), exit 0, 3.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 08:32 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 08:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T08:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8c701c9","commit":"8cbeba4","head_moved":"2026-10-20T08:25:39+00:00","last_fetch":"2026-10-20T08:32:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8c701c9","dashboard":"8c701c9","lab-api":"8c701c9","lab-sync":"8c701c9","research":"8c701c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":72.0,"restarts":6,"service":"analyzer","state":"running","uptime_s":4034},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":144458},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":11,"service":"dashboard","state":"running","uptime_s":4157},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":144458},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":111399},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":6,"service":"lab-api","state":"running","uptime_s":4170},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.4,"restarts":6,"service":"lab-sync","state":"running","uptime_s":4207},{"commit":null,"cpu_pct":0.14,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":202.3,"restarts":6,"service":"research","state":"running","uptime_s":4186},{"commit":"a21d6984b525","cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.4,"restarts":0,"service":"trader","state":"running","uptime_s":73346}],"cron":{"lab_ops":{"at":"2026-10-20T08:32:02+00:00","exit":0,"seconds":1.3},"lab_watchdog":{"at":"2026-10-20T08:30:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-20T08:07:04+00:00","exit":0,"seconds":3.2}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T08:32:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T08:32:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
