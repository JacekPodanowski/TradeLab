# VPS · 2026-10-20 12:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 50m · restarts 6 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 1d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 52m · restarts 11 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 19h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 1d 10h · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 4h 52m · restarts 6 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 4h 53m · restarts 6 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 4h 52m · restarts 6 · CPU 0.0% · mem 262 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.5% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.1 of 95.8 GB used

## Checkout
- main @ 6080d3d (code 8c701c9) · behind main 1 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-20 12:15 UTC (0m ago) · HEAD last moved 10-20 12:05 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8c701c9 · dashboard 8c701c9 · lab-api 8c701c9 · lab-sync 8c701c9 · research 8c701c9 · trader a21d698 · main's code 8c701c9

## Cron
- lab_ops: last 10-20 12:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 12:15 UTC (1m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-20 12:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 12:15 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 12:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T12:16:03+00:00","checkout":{"behind":1,"branch":"main","changed":1,"code_commit":"8c701c9","commit":"6080d3d","head_moved":"2026-10-20T12:05:53+00:00","last_fetch":"2026-10-20T12:15:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8c701c9","dashboard":"8c701c9","lab-api":"8c701c9","lab-sync":"8c701c9","research":"8c701c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":77.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":17416},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":157840},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":11,"service":"dashboard","state":"running","uptime_s":17538},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.3,"restarts":0,"service":"db","state":"running","uptime_s":157840},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":124781},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.8,"restarts":6,"service":"lab-api","state":"running","uptime_s":17552},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.1,"restarts":6,"service":"lab-sync","state":"running","uptime_s":17589},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":262.1,"restarts":6,"service":"research","state":"running","uptime_s":17568},{"commit":"a21d6984b525","cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.7,"restarts":0,"service":"trader","state":"running","uptime_s":86728}],"cron":{"lab_ops":{"at":"2026-10-20T12:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T12:15:03+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-20T12:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T12:15:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T12:15:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
