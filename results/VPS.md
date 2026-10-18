# VPS · 2026-10-18 09:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 3 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 7d 14h · restarts 0 · CPU 2.6% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 10m · restarts 3 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 12h 55m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (24%)
- **harvester** running · up 47m · restarts 11 · CPU 0.1% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 10m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 0m · restarts 4 · CPU 49.2% · mem 71 MiB of 256 MiB (28%)
- **research** running · up 9m · restarts 3 · CPU 0.5% · mem 776 MiB of 4608 MiB (17%)
- **trader** running (healthy) · up 12h 50m · restarts 0 · CPU 1.9% · mem 193 MiB of 256 MiB (75%)

## Disk
- data/: 6.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 6f3a0c0 (code 86350b1) · behind main 0 (as of the last fetch) · 0 changed tracked file(s)
- last fetch 10-18 09:43 UTC (-1m ago) · HEAD last moved 10-18 09:43 UTC (-1m ago)
- lock files: none

## Code each service runs
- analyzer 38d22ab · dashboard 38d22ab · lab-api 38d22ab · lab-sync 86350b1 · research 38d22ab · trader a21d698 · main's code 86350b1

## Cron
- lab_ops: last 10-18 09:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 09:40 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-18 09:07 UTC (35m ago), exit 0, 4.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 09:42 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 2a644be2870d · Lab 2a644be2870d · the same

## Research
- ON (default: default on) · queue 37 task(s), about 0.0 h · status 10-18 09:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T09:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":0,"code_commit":"86350b1","commit":"6f3a0c0","head_moved":"2026-10-18T09:43:04+00:00","last_fetch":"2026-10-18T09:43:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"38d22ab","dashboard":"38d22ab","lab-api":"38d22ab","lab-sync":"86350b1","research":"38d22ab","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":3,"service":"analyzer","state":"running","uptime_s":433},{"commit":null,"cpu_pct":2.58,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":656712},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.8,"restarts":3,"service":"dashboard","state":"running","uptime_s":616},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":30.3,"restarts":0,"service":"db","state":"running","uptime_s":46505},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.3,"restarts":11,"service":"harvester","state":"running","uptime_s":2829},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":3,"service":"lab-api","state":"running","uptime_s":635},{"commit":null,"cpu_pct":49.17,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":70.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":5},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":775.8,"restarts":3,"service":"research","state":"running","uptime_s":599},{"commit":"a21d6984b525","cpu_pct":1.87,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":192.7,"restarts":0,"service":"trader","state":"running","uptime_s":46216}],"cron":{"lab_ops":{"at":"2026-10-18T09:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T09:40:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-18T09:07:06+00:00","exit":0,"seconds":4.2}},"disk":{"data_gb":6.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":37,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T09:42:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2a644be2870d","bundle_pending":null,"lab_bundle":"2a644be2870d","last_ok":"2026-10-18T09:42:58+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
