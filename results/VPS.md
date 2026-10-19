# VPS · 2026-10-19 14:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 24m · restarts 1 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 21h 39m · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 28m · restarts 6 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 21h 39m · restarts 0 · CPU 10.7% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 12h 28m · restarts 10 · CPU 0.0% · mem 115 MiB of 1024 MiB (11%)
- **lab-api** running (healthy) · up 1h 27m · restarts 1 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 28m · restarts 1 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 1h 28m · restarts 1 · CPU 0.3% · mem 318 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 1h 54m · restarts 0 · CPU 21.3% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ 4090a59 (code 64f80ae) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 14:04 UTC (0m ago) · HEAD last moved 10-19 13:55 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 64f80ae · dashboard 64f80ae · lab-api 64f80ae · lab-sync 64f80ae · research 64f80ae · trader a21d698 · main's code 64f80ae

## Cron
- lab_ops: last 10-19 14:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 14:05 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-19 13:07 UTC (57m ago), exit 0, 2.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 14:04 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader f568bf3b5a2a · Lab f568bf3b5a2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 14:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T14:05:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"64f80ae","commit":"4090a59","head_moved":"2026-10-19T13:55:00+00:00","last_fetch":"2026-10-19T14:04:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"64f80ae","dashboard":"64f80ae","lab-api":"64f80ae","lab-sync":"64f80ae","research":"64f80ae","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.8,"restarts":1,"service":"analyzer","state":"running","uptime_s":5064},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":77980},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.0,"restarts":6,"service":"dashboard","state":"running","uptime_s":5280},{"commit":null,"cpu_pct":10.73,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.2,"restarts":0,"service":"db","state":"running","uptime_s":77980},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":114.7,"restarts":10,"service":"harvester","state":"running","uptime_s":44921},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":1,"service":"lab-api","state":"running","uptime_s":5243},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.3,"restarts":1,"service":"lab-sync","state":"running","uptime_s":5299},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":317.8,"restarts":1,"service":"research","state":"running","uptime_s":5298},{"commit":"a21d6984b525","cpu_pct":21.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.0,"restarts":0,"service":"trader","state":"running","uptime_s":6868}],"cron":{"lab_ops":{"at":"2026-10-19T14:04:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T14:05:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-19T13:07:04+00:00","exit":0,"seconds":2.2}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T14:05:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f568bf3b5a2a","bundle_pending":null,"lab_bundle":"f568bf3b5a2a","last_ok":"2026-10-19T14:04:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
