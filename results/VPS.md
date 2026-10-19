# VPS · 2026-10-19 15:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 50m · restarts 2 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 23h 0m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 53m · restarts 7 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 23h 0m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 13h 49m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 53m · restarts 2 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 2 · CPU 0.0% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 53m · restarts 2 · CPU 0.0% · mem 222 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 3h 15m · restarts 0 · CPU 0.4% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 3fce417 (code a1c9cc5) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 15:25 UTC (0m ago) · HEAD last moved 10-19 15:18 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer a1c9cc5 · dashboard a1c9cc5 · lab-api a1c9cc5 · lab-sync a1c9cc5 · research a1c9cc5 · trader a21d698 · main's code a1c9cc5

## Cron
- lab_ops: last 10-19 15:25 UTC (0m ago), exit 0, 2.1 s
- lab_watchdog: last 10-19 15:25 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-19 15:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 15:25 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader f568bf3b5a2a · Lab f568bf3b5a2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 15:25 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T15:26:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"a1c9cc5","commit":"3fce417","head_moved":"2026-10-19T15:18:53+00:00","last_fetch":"2026-10-19T15:25:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a1c9cc5","dashboard":"a1c9cc5","lab-api":"a1c9cc5","lab-sync":"a1c9cc5","research":"a1c9cc5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":3019},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":82838},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.9,"restarts":7,"service":"dashboard","state":"running","uptime_s":3233},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.0,"restarts":0,"service":"db","state":"running","uptime_s":82838},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.7,"restarts":10,"service":"harvester","state":"running","uptime_s":49778},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":3195},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":3250},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":222.4,"restarts":2,"service":"research","state":"running","uptime_s":3225},{"commit":"a21d6984b525","cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.6,"restarts":0,"service":"trader","state":"running","uptime_s":11725}],"cron":{"lab_ops":{"at":"2026-10-19T15:25:04+00:00","exit":0,"seconds":2.1},"lab_watchdog":{"at":"2026-10-19T15:25:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-19T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T15:25:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f568bf3b5a2a","bundle_pending":null,"lab_bundle":"f568bf3b5a2a","last_ok":"2026-10-19T15:25:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
