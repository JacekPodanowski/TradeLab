# VPS · 2026-10-19 12:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12m · restarts 0 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 19h 57m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 52m · restarts 5 · CPU 0.4% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 19h 57m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 10h 46m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 12m · restarts 0 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 12m · restarts 0 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 12m · restarts 0 · CPU 0.5% · mem 187 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 12m · restarts 0 · CPU 0.5% · mem 87 MiB of 512 MiB (17%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ 04a35de (code 5958b29) · behind main 1 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-19 12:22 UTC (0m ago) · HEAD last moved 10-19 12:05 UTC (17m ago)
- lock files: none

## Code each service runs
- analyzer 5958b29 · dashboard 5958b29 · lab-api 5958b29 · lab-sync 5958b29 · research 5958b29 · trader a21d698 · main's code 5958b29

## Cron
- lab_ops: last 10-19 12:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 12:20 UTC (2m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-19 12:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 12:22 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 9bcb27ee2071 · Lab 9bcb27ee2071 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 12:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T12:23:02+00:00","checkout":{"behind":1,"branch":"main","changed":3,"code_commit":"5958b29","commit":"04a35de","head_moved":"2026-10-19T12:05:08+00:00","last_fetch":"2026-10-19T12:22:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5958b29","dashboard":"5958b29","lab-api":"5958b29","lab-sync":"5958b29","research":"5958b29","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":746},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":71858},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":5,"service":"dashboard","state":"running","uptime_s":6725},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.1,"restarts":0,"service":"db","state":"running","uptime_s":71858},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.7,"restarts":10,"service":"harvester","state":"running","uptime_s":38799},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":746},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.5,"restarts":0,"service":"lab-sync","state":"running","uptime_s":746},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":187.1,"restarts":0,"service":"research","state":"running","uptime_s":746},{"commit":"a21d6984b525","cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":86.8,"restarts":0,"service":"trader","state":"running","uptime_s":746}],"cron":{"lab_ops":{"at":"2026-10-19T12:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T12:20:03+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-19T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T12:22:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9bcb27ee2071","bundle_pending":null,"lab_bundle":"9bcb27ee2071","last_ok":"2026-10-19T12:22:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
