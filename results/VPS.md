# VPS · 2026-10-23 23:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 16m · restarts 5 · CPU 0.0% · mem 157 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 5d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 19m · restarts 27 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 7h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 1h 16m · restarts 25 · CPU 1.6% · mem 389 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 9h 19m · restarts 5 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 9h 19m · restarts 5 · CPU 0.0% · mem 122 MiB of 256 MiB (47%)
- **research** running · up 9h 19m · restarts 5 · CPU 102.3% · mem 623 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 13h · restarts 0 · CPU 0.5% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ ba25bb2 (code cd6072c) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 23:36 UTC (0m ago) · HEAD last moved 10-23 23:29 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-23 23:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 23:35 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-23 23:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 23:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 23:35 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T23:37:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"cd6072c","commit":"ba25bb2","head_moved":"2026-10-23T23:29:18+00:00","last_fetch":"2026-10-23T23:36:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":156.9,"restarts":5,"service":"analyzer","state":"running","uptime_s":33363},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":457899},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.3,"restarts":27,"service":"dashboard","state":"running","uptime_s":33569},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.4,"restarts":0,"service":"db","state":"running","uptime_s":457899},{"commit":null,"cpu_pct":1.56,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":389.4,"restarts":25,"service":"harvester","state":"running","uptime_s":4603},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.2,"restarts":5,"service":"lab-api","state":"running","uptime_s":33568},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.5,"restarts":5,"service":"lab-sync","state":"running","uptime_s":33574},{"commit":null,"cpu_pct":102.3,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":623.2,"restarts":5,"service":"research","state":"running","uptime_s":33564},{"commit":"efc9857b8379","cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.1,"restarts":0,"service":"trader","state":"running","uptime_s":134115}],"cron":{"lab_ops":{"at":"2026-10-23T23:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T23:35:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-23T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T23:35:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T23:36:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
