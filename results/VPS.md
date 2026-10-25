# VPS · 2026-10-25 00:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 29m · restarts 9 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 6d 8h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 31m · restarts 31 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 8h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 26m · restarts 63 · CPU 7.9% · mem 485 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 10h 31m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 32m · restarts 9 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 10h 31m · restarts 9 · CPU 0.0% · mem 372 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 14h · restarts 0 · CPU 1.1% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 3edff18 (code c94e2b4) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-25 00:49 UTC (0m ago) · HEAD last moved 10-25 00:35 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-25 00:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 00:50 UTC (-1m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-25 00:07 UTC (42m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 00:49 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 00:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T00:50:04+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"c94e2b4","commit":"3edff18","head_moved":"2026-10-25T00:35:57+00:00","last_fetch":"2026-10-25T00:49:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.6,"restarts":9,"service":"analyzer","state":"running","uptime_s":37755},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":548680},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.3,"restarts":31,"service":"dashboard","state":"running","uptime_s":37892},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.2,"restarts":0,"service":"db","state":"running","uptime_s":548680},{"commit":null,"cpu_pct":7.89,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":485.1,"restarts":63,"service":"harvester","state":"running","uptime_s":1565},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":37885},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.5,"restarts":9,"service":"lab-sync","state":"running","uptime_s":37925},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":371.5,"restarts":9,"service":"research","state":"running","uptime_s":37886},{"commit":"efc9857b8379","cpu_pct":1.11,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.3,"restarts":0,"service":"trader","state":"running","uptime_s":224896}],"cron":{"lab_ops":{"at":"2026-10-25T00:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T00:50:05+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-25T00:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T00:49:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T00:49:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
