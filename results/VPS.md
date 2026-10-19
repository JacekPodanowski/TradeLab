# VPS · 2026-10-19 14:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 46m · restarts 1 · CPU 0.0% · mem 48 MiB of 1984 MiB (2%)
- **autoheal** running (healthy) · up 22h 1m · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 49m · restarts 6 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 22h 1m · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 12h 50m · restarts 10 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 1h 49m · restarts 1 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 50m · restarts 1 · CPU 0.0% · mem 116 MiB of 256 MiB (46%)
- **research** running · up 1h 50m · restarts 1 · CPU 0.2% · mem 339 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 2h 16m · restarts 0 · CPU 0.4% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.0 of 95.8 GB used

## Checkout
- main @ c56a4d5 (code 64f80ae) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-19 14:26 UTC (0m ago) · HEAD last moved 10-19 14:26 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 64f80ae · dashboard 64f80ae · lab-api 64f80ae · lab-sync 64f80ae · research 64f80ae · trader a21d698 · main's code 64f80ae

## Cron
- lab_ops: last 10-19 14:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-19 14:25 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-19 14:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-19 14:26 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader f568bf3b5a2a · Lab f568bf3b5a2a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-19 14:27 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-18 15:48:22 UTC (2×): `2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command`

```json vps-facts
{"at":"2026-10-19T14:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"64f80ae","commit":"c56a4d5","head_moved":"2026-10-19T14:26:37+00:00","last_fetch":"2026-10-19T14:26:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"64f80ae","dashboard":"64f80ae","lab-api":"64f80ae","lab-sync":"64f80ae","research":"64f80ae","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":47.9,"restarts":1,"service":"analyzer","state":"running","uptime_s":6383},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":79299},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.0,"restarts":6,"service":"dashboard","state":"running","uptime_s":6599},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.1,"restarts":0,"service":"db","state":"running","uptime_s":79299},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.7,"restarts":10,"service":"harvester","state":"running","uptime_s":46240},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":6562},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.5,"restarts":1,"service":"lab-sync","state":"running","uptime_s":6618},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":339.1,"restarts":1,"service":"research","state":"running","uptime_s":6617},{"commit":"a21d6984b525","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.0,"restarts":0,"service":"trader","state":"running","uptime_s":8187}],"cron":{"lab_ops":{"at":"2026-10-19T14:26:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-19T14:25:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-19T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-18 15:48:22","line":"2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-19T14:27:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f568bf3b5a2a","bundle_pending":null,"lab_bundle":"f568bf3b5a2a","last_ok":"2026-10-19T14:26:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
