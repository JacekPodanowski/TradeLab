# VPS · 2026-10-19 23:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 39m · restarts 3 · CPU 0.0% · mem 143 MiB of 1984 MiB (7%)
- **autoheal** running (healthy) · up 1d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 39m · restarts 8 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 7h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 22h 18m · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 6h 40m · restarts 3 · CPU 0.2% · mem 65 MiB of 256 MiB (26%)
- **lab-sync** running · up 6h 40m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 6h 39m · restarts 3 · CPU 100.9% · mem 623 MiB of 5632 MiB (11%)
- **trader** running (healthy) · up 11h 44m · restarts 0 · CPU 8.1% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ b2b7f13 (code a13e58e) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 23:54 UTC (0m ago) · HEAD last moved 10-19 23:47 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer a13e58e · dashboard a13e58e · lab-api a13e58e · lab-sync a13e58e · research a13e58e · trader a21d698 · main's code a13e58e

## Cron
- lab_ops: last 10-19 23:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 23:55 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-19 23:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 23:54 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader d924c7eaf0f2 · Lab d924c7eaf0f2 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 23:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-19T23:55:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a13e58e","commit":"b2b7f13","head_moved":"2026-10-19T23:47:52+00:00","last_fetch":"2026-10-19T23:54:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a13e58e","dashboard":"a13e58e","lab-api":"a13e58e","lab-sync":"a13e58e","research":"a13e58e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":143.1,"restarts":3,"service":"analyzer","state":"running","uptime_s":23957},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":113380},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":8,"service":"dashboard","state":"running","uptime_s":23988},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.0,"restarts":0,"service":"db","state":"running","uptime_s":113380},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":80320},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":3,"service":"lab-api","state":"running","uptime_s":24010},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.5,"restarts":3,"service":"lab-sync","state":"running","uptime_s":24039},{"commit":null,"cpu_pct":100.93,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":623.2,"restarts":3,"service":"research","state":"running","uptime_s":23994},{"commit":"a21d6984b525","cpu_pct":8.07,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.4,"restarts":0,"service":"trader","state":"running","uptime_s":42267}],"cron":{"lab_ops":{"at":"2026-10-19T23:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T23:55:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-19T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T23:54:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d924c7eaf0f2","bundle_pending":null,"lab_bundle":"d924c7eaf0f2","last_ok":"2026-10-19T23:54:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
