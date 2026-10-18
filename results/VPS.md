# VPS · 2026-10-18 09:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 13m · restarts 4 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 15m · restarts 4 · CPU 0.2% · mem 95 MiB of 256 MiB (37%)
- **db** running (healthy) · up 13h 11m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (24%)
- **harvester** running · up 1m · restarts 12 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 15m · restarts 4 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 16m · restarts 4 · CPU 0.0% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 14m · restarts 4 · CPU 63.9% · mem 178 MiB of 4608 MiB (4%)
- **trader** running (healthy) · up 13h 6m · restarts 0 · CPU 0.8% · mem 190 MiB of 256 MiB (74%)

## Disk
- data/: 6.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 9ae499e (code 86350b1) · behind main 0 (as of the last fetch) · 0 changed tracked file(s)
- last fetch 10-18 09:58 UTC (0m ago) · HEAD last moved 10-18 09:58 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 86350b1 · dashboard 86350b1 · lab-api 86350b1 · lab-sync 86350b1 · research 86350b1 · trader a21d698 · main's code 86350b1

## Cron
- lab_ops: last 10-18 09:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 09:55 UTC (4m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-18 09:07 UTC (51m ago), exit 0, 4.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 09:58 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 2a644be2870d · Lab 2a644be2870d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 09:58 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T09:59:02+00:00","checkout":{"behind":0,"branch":"main","changed":0,"code_commit":"86350b1","commit":"9ae499e","head_moved":"2026-10-18T09:58:41+00:00","last_fetch":"2026-10-18T09:58:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"86350b1","dashboard":"86350b1","lab-api":"86350b1","lab-sync":"86350b1","research":"86350b1","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":4,"service":"analyzer","state":"running","uptime_s":790},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":657671},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.9,"restarts":4,"service":"dashboard","state":"running","uptime_s":914},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":30.3,"restarts":0,"service":"db","state":"running","uptime_s":47465},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.8,"restarts":12,"service":"harvester","state":"running","uptime_s":111},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":931},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.5,"restarts":4,"service":"lab-sync","state":"running","uptime_s":965},{"commit":null,"cpu_pct":63.89,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":177.7,"restarts":4,"service":"research","state":"running","uptime_s":843},{"commit":"a21d6984b525","cpu_pct":0.83,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":190.2,"restarts":0,"service":"trader","state":"running","uptime_s":47175}],"cron":{"lab_ops":{"at":"2026-10-18T09:58:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T09:55:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-18T09:07:06+00:00","exit":0,"seconds":4.2}},"disk":{"data_gb":6.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T09:58:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2a644be2870d","bundle_pending":null,"lab_bundle":"2a644be2870d","last_ok":"2026-10-18T09:58:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
