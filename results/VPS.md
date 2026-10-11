# VPS · 2026-10-11 22:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 13m · restarts 14 · CPU 0.0% · mem 192 MiB of 768 MiB (25%)
- **autoheal** running (healthy) · up 1d 3h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3h 42m · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 13h 38m · restarts 0 · CPU 0.0% · mem 181 MiB of 1024 MiB (18%)
- **lab-api** running (healthy) · up 1h 16m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 16m · restarts 14 · CPU 0.0% · mem 84 MiB of 256 MiB (33%)
- **research** running · up 1h 15m · restarts 14 · CPU 0.0% · mem 266 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 4h 45m · restarts 0 · CPU 0.8% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 3.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.8 of 95.8 GB used

## Checkout
- main @ beb30d1 (code bd73c67) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-11 22:53 UTC (0m ago) · HEAD last moved 10-11 22:38 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer bd73c67 · dashboard 7d3ab9f · lab-api bd73c67 · lab-sync bd73c67 · research bd73c67 · trader b62f120 · main's code bd73c67

## Cron
- lab_ops: last 10-11 22:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 22:50 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-11 22:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 22:53 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader e18c00929609 · Lab dfda89aea40d · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 22:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T22:54:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"bd73c67","commit":"beb30d1","head_moved":"2026-10-11T22:38:52+00:00","last_fetch":"2026-10-11T22:53:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"bd73c67","dashboard":"7d3ab9f","lab-api":"bd73c67","lab-sync":"bd73c67","research":"bd73c67","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":192.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":4396},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":99372},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.1,"restarts":0,"service":"db","state":"running","uptime_s":13359},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":181.2,"restarts":0,"service":"harvester","state":"running","uptime_s":49101},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":4568},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":83.9,"restarts":14,"service":"lab-sync","state":"running","uptime_s":4617},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":266.3,"restarts":14,"service":"research","state":"running","uptime_s":4554},{"commit":"b62f12030ea2","cpu_pct":0.8,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.3,"restarts":0,"service":"trader","state":"running","uptime_s":17158}],"cron":{"lab_ops":{"at":"2026-10-11T22:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T22:50:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-11T22:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.8},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T22:53:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e18c00929609","bundle_pending":null,"lab_bundle":"dfda89aea40d","last_ok":"2026-10-11T22:53:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
