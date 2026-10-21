# VPS · 2026-10-21 15:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 24m · restarts 6 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 2d 23h · restarts 0 · CPU 3.6% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 26m · restarts 19 · CPU 0.7% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 23h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 31m · restarts 2 · CPU 5.0% · mem 446 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 1h 26m · restarts 6 · CPU 0.8% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 1h 27m · restarts 7 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 1h 26m · restarts 7 · CPU 0.0% · mem 222 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 6.0% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ aa4d4cf (code 79582a7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 15:54 UTC (0m ago) · HEAD last moved 10-21 15:46 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 15:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 15:55 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-21 15:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 15:54 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 15:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T15:55:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"79582a7","commit":"aa4d4cf","head_moved":"2026-10-21T15:46:52+00:00","last_fetch":"2026-10-21T15:54:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":6,"service":"analyzer","state":"running","uptime_s":5046},{"commit":null,"cpu_pct":3.56,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":257380},{"commit":null,"cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":19,"service":"dashboard","state":"running","uptime_s":5197},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.0,"restarts":0,"service":"db","state":"running","uptime_s":257380},{"commit":null,"cpu_pct":5.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":446.5,"restarts":2,"service":"harvester","state":"running","uptime_s":5499},{"commit":null,"cpu_pct":0.78,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":6,"service":"lab-api","state":"running","uptime_s":5219},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.8,"restarts":7,"service":"lab-sync","state":"running","uptime_s":5222},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":222.2,"restarts":7,"service":"research","state":"running","uptime_s":5181},{"commit":"a21d6984b525","cpu_pct":5.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":94164}],"cron":{"lab_ops":{"at":"2026-10-21T15:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T15:55:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-21T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T15:55:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T15:54:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
