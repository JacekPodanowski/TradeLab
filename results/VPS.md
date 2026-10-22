# VPS · 2026-10-22 10:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 0 · CPU 0.0% · mem 49 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 17h · restarts 0 · CPU 4.8% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 8h 2m · restarts 22 · CPU 0.2% · mem 140 MiB of 256 MiB (55%)
- **db** running (healthy) · up 3d 17h · restarts 0 · CPU 5.9% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 12m · restarts 10 · CPU 3.4% · mem 401 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 8m · restarts 0 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8m · restarts 0 · CPU 0.0% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 6m · restarts 0 · CPU 0.0% · mem 186 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 8m · restarts 0 · CPU 0.3% · mem 134 MiB of 512 MiB (26%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.0 of 95.8 GB used

## Checkout
- main @ f2e4b4f (code 1181716) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 10:15 UTC (0m ago) · HEAD last moved 10-22 10:14 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader 0352b6b · main's code 1181716

## Cron
- lab_ops: last 10-22 10:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 10:15 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-22 10:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 10:15 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 10:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-trader: 2026-10-22 10:15:40 UTC (9×): `FileNotFoundError: [Errno 2] No such file or directory: '/app/control/symbols.yaml'`

```json vps-facts
{"at":"2026-10-22T10:16:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1181716","commit":"f2e4b4f","head_moved":"2026-10-22T10:14:37+00:00","last_fetch":"2026-10-22T10:15:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"0352b6b"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":481},{"commit":null,"cpu_pct":4.76,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":323439},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":139.7,"restarts":22,"service":"dashboard","state":"running","uptime_s":28931},{"commit":null,"cpu_pct":5.88,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":323439},{"commit":null,"cpu_pct":3.35,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":400.9,"restarts":10,"service":"harvester","state":"running","uptime_s":4368},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":0,"service":"lab-api","state":"running","uptime_s":481},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":481},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":185.5,"restarts":0,"service":"research","state":"running","uptime_s":380},{"commit":"0352b6b51cdf","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":134.0,"restarts":0,"service":"trader","state":"running","uptime_s":481}],"cron":{"lab_ops":{"at":"2026-10-22T10:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T10:15:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-22T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.0},"errors":{"tradelab-trader":{"count":9,"last":"2026-10-22 10:15:40","line":"FileNotFoundError: [Errno 2] No such file or directory: '/app/control/symbols.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T10:15:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T10:15:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
