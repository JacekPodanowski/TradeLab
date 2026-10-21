# VPS · 2026-10-21 10:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 44m · restarts 4 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 44m · restarts 17 · CPU 5.8% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 17h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 20m · restarts 2 · CPU 17.0% · mem 389 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 2h 43m · restarts 4 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 44m · restarts 5 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 2h 44m · restarts 5 · CPU 118.9% · mem 451 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 20h 14m · restarts 0 · CPU 90.2% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 06c7354 (code d7bf65a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 09:59 UTC (0m ago) · HEAD last moved 10-21 09:53 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer d7bf65a · dashboard d7bf65a · lab-api d7bf65a · lab-sync d7bf65a · research d7bf65a · trader a21d698 · main's code d7bf65a

## Cron
- lab_ops: last 10-21 09:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 10:00 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-21 09:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 09:59 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 09:58 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T10:00:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d7bf65a","commit":"06c7354","head_moved":"2026-10-21T09:53:24+00:00","last_fetch":"2026-10-21T09:59:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d7bf65a","dashboard":"d7bf65a","lab-api":"d7bf65a","lab-sync":"d7bf65a","research":"d7bf65a","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.5,"restarts":4,"service":"analyzer","state":"running","uptime_s":9855},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":236079},{"commit":null,"cpu_pct":5.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":17,"service":"dashboard","state":"running","uptime_s":9857},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":236079},{"commit":null,"cpu_pct":16.98,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":388.9,"restarts":2,"service":"harvester","state":"running","uptime_s":4834},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":9812},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.6,"restarts":5,"service":"lab-sync","state":"running","uptime_s":9871},{"commit":null,"cpu_pct":118.91,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":450.7,"restarts":5,"service":"research","state":"running","uptime_s":9861},{"commit":"a21d6984b525","cpu_pct":90.18,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.3,"restarts":0,"service":"trader","state":"running","uptime_s":72864}],"cron":{"lab_ops":{"at":"2026-10-21T09:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T10:00:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-21T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T09:58:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T09:59:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
