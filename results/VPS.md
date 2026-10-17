# VPS · 2026-10-17 21:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10m · restarts 0 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 1h · restarts 0 · CPU 12.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 9m · restarts 0 · CPU 0.3% · mem 111 MiB of 256 MiB (44%)
- **db** running (healthy) · up 15m · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (21%)
- **harvester** running · up 23m · restarts 12 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 10m · restarts 0 · CPU 64.5% · mem 71 MiB of 256 MiB (28%)
- **lab-sync** running · up 10m · restarts 0 · CPU 0.0% · mem 76 MiB of 256 MiB (30%)
- **research** running · up 10m · restarts 0 · CPU 1.5% · mem 152 MiB of 4608 MiB (3%)
- **trader** running (healthy) · up 10m · restarts 0 · CPU 39.0% · mem 184 MiB of 256 MiB (72%)

## Disk
- data/: 6.07 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ f0bf340 (code 8abf675) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 21:02 UTC (0m ago) · HEAD last moved 10-17 20:52 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8abf675 · dashboard 8abf675 · lab-api 8abf675 · lab-sync 8abf675 · research 8abf675 · trader a21d698 · main's code 8abf675

## Cron
- lab_ops: last 10-17 21:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 21:00 UTC (2m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-17 20:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 21:02 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader b55e5fb507fb · Lab b55e5fb507fb · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-17 21:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T21:03:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8abf675","commit":"f0bf340","head_moved":"2026-10-17T20:52:52+00:00","last_fetch":"2026-10-17T21:02:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8abf675","dashboard":"8abf675","lab-api":"8abf675","lab-sync":"8abf675","research":"8abf675","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":615},{"commit":null,"cpu_pct":12.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":611111},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":111.4,"restarts":0,"service":"dashboard","state":"running","uptime_s":588},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":27.5,"restarts":0,"service":"db","state":"running","uptime_s":904},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":12.0,"restarts":12,"service":"harvester","state":"running","uptime_s":1418},{"commit":null,"cpu_pct":64.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":75.6,"restarts":0,"service":"lab-sync","state":"running","uptime_s":615},{"commit":null,"cpu_pct":1.47,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":152.0,"restarts":0,"service":"research","state":"running","uptime_s":615},{"commit":"a21d6984b525","cpu_pct":39.02,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":184.3,"restarts":0,"service":"trader","state":"running","uptime_s":615}],"cron":{"lab_ops":{"at":"2026-10-17T21:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T21:00:04+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-17T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.07,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T21:02:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b55e5fb507fb","bundle_pending":null,"lab_bundle":"b55e5fb507fb","last_ok":"2026-10-17T21:02:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
