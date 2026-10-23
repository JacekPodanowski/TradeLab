# VPS · 2026-10-23 18:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 50m · restarts 5 · CPU 0.0% · mem 75 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 5d 1h · restarts 0 · CPU 2.4% · mem 8 MiB of 64 MiB (13%)
- **dashboard** running (healthy) · up 3h 53m · restarts 27 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 1h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 50m · restarts 23 · CPU 1.7% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 53m · restarts 5 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 53m · restarts 5 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 3h 53m · restarts 5 · CPU 0.0% · mem 243 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 7h · restarts 0 · CPU 3.2% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 4da3264 (code cd6072c) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 18:10 UTC (0m ago) · HEAD last moved 10-23 17:58 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-23 18:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 18:10 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-23 18:07 UTC (3m ago), exit 0, 3.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 18:10 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 18:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T18:11:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"cd6072c","commit":"4da3264","head_moved":"2026-10-23T17:58:47+00:00","last_fetch":"2026-10-23T18:10:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.3,"restarts":5,"service":"analyzer","state":"running","uptime_s":13802},{"commit":null,"cpu_pct":2.42,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":438338},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":27,"service":"dashboard","state":"running","uptime_s":14008},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.7,"restarts":0,"service":"db","state":"running","uptime_s":438338},{"commit":null,"cpu_pct":1.72,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.7,"restarts":23,"service":"harvester","state":"running","uptime_s":3052},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":5,"service":"lab-api","state":"running","uptime_s":14007},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.2,"restarts":5,"service":"lab-sync","state":"running","uptime_s":14013},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":243.2,"restarts":5,"service":"research","state":"running","uptime_s":14003},{"commit":"efc9857b8379","cpu_pct":3.19,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.7,"restarts":0,"service":"trader","state":"running","uptime_s":114554}],"cron":{"lab_ops":{"at":"2026-10-23T18:10:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T18:10:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-23T18:07:05+00:00","exit":0,"seconds":3.2}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T18:10:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T18:10:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
