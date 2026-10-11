# VPS · 2026-10-11 21:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 14 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 2h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2h 47m · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 12h 43m · restarts 0 · CPU 0.0% · mem 171 MiB of 1024 MiB (17%)
- **lab-api** running (healthy) · up 21m · restarts 8 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 14 · CPU 0.0% · mem 64 MiB of 256 MiB (25%)
- **research** running · up 20m · restarts 14 · CPU 0.0% · mem 193 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 3h 50m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 3.51 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.7 of 95.8 GB used

## Checkout
- main @ e3ca128 (code bd73c67) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-11 21:58 UTC (0m ago) · HEAD last moved 10-11 21:52 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer bd73c67 · dashboard 7d3ab9f · lab-api bd73c67 · lab-sync bd73c67 · research bd73c67 · trader b62f120 · main's code bd73c67

## Cron
- lab_ops: last 10-11 21:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 21:55 UTC (4m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-11 21:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 21:58 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 77667a08534d · Lab 77667a08534d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 21:58 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T21:59:02+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"bd73c67","commit":"e3ca128","head_moved":"2026-10-11T21:52:35+00:00","last_fetch":"2026-10-11T21:58:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"bd73c67","dashboard":"7d3ab9f","lab-api":"bd73c67","lab-sync":"bd73c67","research":"bd73c67","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":14,"service":"analyzer","state":"running","uptime_s":1096},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":96072},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.6,"restarts":0,"service":"db","state":"running","uptime_s":10059},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":171.4,"restarts":0,"service":"harvester","state":"running","uptime_s":45801},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":8,"service":"lab-api","state":"running","uptime_s":1268},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":64.5,"restarts":14,"service":"lab-sync","state":"running","uptime_s":1317},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":193.3,"restarts":14,"service":"research","state":"running","uptime_s":1254},{"commit":"b62f12030ea2","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.3,"restarts":0,"service":"trader","state":"running","uptime_s":13858}],"cron":{"lab_ops":{"at":"2026-10-11T21:58:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T21:55:02+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-11T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.51,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.7},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T21:58:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"77667a08534d","bundle_pending":null,"lab_bundle":"77667a08534d","last_ok":"2026-10-11T21:58:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
