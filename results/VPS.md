# VPS · 2026-10-21 12:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 31m · restarts 5 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 19h · restarts 0 · CPU 9.8% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 31m · restarts 18 · CPU 0.5% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 19h · restarts 0 · CPU 19.8% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 43m · restarts 1 · CPU 57.9% · mem 389 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 31m · restarts 5 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 32m · restarts 6 · CPU 0.0% · mem 89 MiB of 256 MiB (35%)
- **research** running · up 31m · restarts 6 · CPU 123.8% · mem 587 MiB of 5632 MiB (10%)
- **trader** running (healthy) · up 22h 21m · restarts 0 · CPU 0.4% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 28622cd (code 31441dd) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-21 12:06 UTC (0m ago) · HEAD last moved 10-21 11:51 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 31441dd · dashboard 31441dd · lab-api 31441dd · lab-sync 31441dd · research 31441dd · trader a21d698 · main's code 31441dd

## Cron
- lab_ops: last 10-21 12:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 12:05 UTC (1m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-21 12:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 12:06 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 12:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T12:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"31441dd","commit":"28622cd","head_moved":"2026-10-21T11:51:24+00:00","last_fetch":"2026-10-21T12:06:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"31441dd","dashboard":"31441dd","lab-api":"31441dd","lab-sync":"31441dd","research":"31441dd","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":71.8,"restarts":5,"service":"analyzer","state":"running","uptime_s":1873},{"commit":null,"cpu_pct":9.76,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":243699},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.7,"restarts":18,"service":"dashboard","state":"running","uptime_s":1917},{"commit":null,"cpu_pct":19.79,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":243699},{"commit":null,"cpu_pct":57.85,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":388.7,"restarts":1,"service":"harvester","state":"running","uptime_s":2627},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":1876},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.3,"restarts":6,"service":"lab-sync","state":"running","uptime_s":1923},{"commit":null,"cpu_pct":123.85,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":586.8,"restarts":6,"service":"research","state":"running","uptime_s":1879},{"commit":"a21d6984b525","cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.7,"restarts":0,"service":"trader","state":"running","uptime_s":80483}],"cron":{"lab_ops":{"at":"2026-10-21T12:06:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T12:05:05+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-21T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T12:06:17+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T12:06:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
