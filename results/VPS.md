# VPS · 2026-10-11 23:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 16 · CPU 0.0% · mem 46 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 4h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4h 39m · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 14h 35m · restarts 0 · CPU 59.4% · mem 625 MiB of 1024 MiB (61%)
- **lab-api** running (healthy) · up 4m · restarts 10 · CPU 2.2% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 4m · restarts 16 · CPU 0.0% · mem 63 MiB of 256 MiB (25%)
- **research** running · up 4m · restarts 16 · CPU 0.0% · mem 177 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 5h 42m · restarts 0 · CPU 11.3% · mem 67 MiB of 256 MiB (26%)

## Disk
- data/: 3.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.8 of 95.8 GB used

## Checkout
- main @ adff2b3 (code c2bfd2d) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-11 23:50 UTC (0m ago) · HEAD last moved 10-11 23:46 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer c2bfd2d · dashboard 7d3ab9f · lab-api c2bfd2d · lab-sync c2bfd2d · research c2bfd2d · trader b62f120 · main's code c2bfd2d

## Cron
- lab_ops: last 10-11 23:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 23:50 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-11 23:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 23:50 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader ed46cf0c8211 · Lab 207c9a372bac · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 23:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T23:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"c2bfd2d","commit":"adff2b3","head_moved":"2026-10-11T23:46:12+00:00","last_fetch":"2026-10-11T23:50:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c2bfd2d","dashboard":"7d3ab9f","lab-api":"c2bfd2d","lab-sync":"c2bfd2d","research":"c2bfd2d","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":46.0,"restarts":16,"service":"analyzer","state":"running","uptime_s":15},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":102792},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.1,"restarts":0,"service":"db","state":"running","uptime_s":16778},{"commit":null,"cpu_pct":59.35,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":624.9,"restarts":0,"service":"harvester","state":"running","uptime_s":52520},{"commit":null,"cpu_pct":2.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":10,"service":"lab-api","state":"running","uptime_s":289},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":63.0,"restarts":16,"service":"lab-sync","state":"running","uptime_s":296},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":177.0,"restarts":16,"service":"research","state":"running","uptime_s":244},{"commit":"b62f12030ea2","cpu_pct":11.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.0,"restarts":0,"service":"trader","state":"running","uptime_s":20578}],"cron":{"lab_ops":{"at":"2026-10-11T23:50:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T23:50:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-11T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.8},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T23:50:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ed46cf0c8211","bundle_pending":null,"lab_bundle":"207c9a372bac","last_ok":"2026-10-11T23:50:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
