# VPS · 2026-10-23 15:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 24m · restarts 5 · CPU 103.9% · mem 90 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 23h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 27m · restarts 27 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 4d 23h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 55m · restarts 22 · CPU 3.3% · mem 374 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 1h 27m · restarts 5 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 27m · restarts 5 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 1h 27m · restarts 5 · CPU 0.0% · mem 204 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 1d 5h · restarts 0 · CPU 5.2% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 582a95d (code cd6072c) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 15:44 UTC (0m ago) · HEAD last moved 10-23 15:36 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-23 15:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 15:45 UTC (0m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-23 15:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 15:44 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 15:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T15:45:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"cd6072c","commit":"582a95d","head_moved":"2026-10-23T15:36:32+00:00","last_fetch":"2026-10-23T15:44:54+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":103.91,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":90.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":5045},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":429581},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.7,"restarts":27,"service":"dashboard","state":"running","uptime_s":5251},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.0,"restarts":0,"service":"db","state":"running","uptime_s":429581},{"commit":null,"cpu_pct":3.31,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":374.5,"restarts":22,"service":"harvester","state":"running","uptime_s":3304},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":5249},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.1,"restarts":5,"service":"lab-sync","state":"running","uptime_s":5255},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":204.4,"restarts":5,"service":"research","state":"running","uptime_s":5245},{"commit":"efc9857b8379","cpu_pct":5.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.5,"restarts":0,"service":"trader","state":"running","uptime_s":105796}],"cron":{"lab_ops":{"at":"2026-10-23T15:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T15:45:04+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-23T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T15:44:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T15:44:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
