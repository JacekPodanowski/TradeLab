# VPS · 2026-10-20 07:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 1d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 14m · restarts 11 · CPU 26.6% · mem 77 MiB of 256 MiB (30%)
- **db** running (healthy) · up 1d 15h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1d 6h · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 14m · restarts 6 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 15m · restarts 6 · CPU 0.0% · mem 87 MiB of 256 MiB (34%)
- **research** running · up 14m · restarts 6 · CPU 0.0% · mem 165 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 19h 27m · restarts 0 · CPU 0.4% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.0 of 95.8 GB used

## Checkout
- main @ 865e0bd (code 8c701c9) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-20 07:37 UTC (0m ago) · HEAD last moved 10-20 07:23 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8c701c9 · dashboard 8c701c9 · lab-api 8c701c9 · lab-sync 8c701c9 · research 8c701c9 · trader a21d698 · main's code 8c701c9

## Cron
- lab_ops: last 10-20 07:37 UTC (0m ago), exit 0, 1.0 s
- lab_watchdog: last 10-20 07:35 UTC (2m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-20 07:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 07:37 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 07:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T07:38:01+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"8c701c9","commit":"865e0bd","head_moved":"2026-10-20T07:23:02+00:00","last_fetch":"2026-10-20T07:37:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8c701c9","dashboard":"8c701c9","lab-api":"8c701c9","lab-sync":"8c701c9","research":"8c701c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":6,"service":"analyzer","state":"running","uptime_s":733},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":141157},{"commit":null,"cpu_pct":26.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.7,"restarts":11,"service":"dashboard","state":"running","uptime_s":856},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.0,"restarts":0,"service":"db","state":"running","uptime_s":141157},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":10,"service":"harvester","state":"running","uptime_s":108098},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":6,"service":"lab-api","state":"running","uptime_s":869},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":87.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":907},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":165.3,"restarts":6,"service":"research","state":"running","uptime_s":886},{"commit":"a21d6984b525","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.3,"restarts":0,"service":"trader","state":"running","uptime_s":70045}],"cron":{"lab_ops":{"at":"2026-10-20T07:37:03+00:00","exit":0,"seconds":1.0},"lab_watchdog":{"at":"2026-10-20T07:35:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-20T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T07:37:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T07:37:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
