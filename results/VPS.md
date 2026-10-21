# VPS · 2026-10-21 12:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 19m · restarts 5 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 20h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 19m · restarts 18 · CPU 0.7% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 2d 20h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 31m · restarts 1 · CPU 8.1% · mem 383 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 1h 19m · restarts 5 · CPU 0.5% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 20m · restarts 6 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 1h 19m · restarts 6 · CPU 0.0% · mem 206 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 23h 9m · restarts 0 · CPU 0.8% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 514ea2f (code 31441dd) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 12:54 UTC (0m ago) · HEAD last moved 10-21 12:53 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer 31441dd · dashboard 31441dd · lab-api 31441dd · lab-sync 31441dd · research 31441dd · trader a21d698 · main's code 31441dd

## Cron
- lab_ops: last 10-21 12:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 12:55 UTC (0m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-21 12:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 12:54 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 12:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T12:55:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"31441dd","commit":"514ea2f","head_moved":"2026-10-21T12:53:39+00:00","last_fetch":"2026-10-21T12:54:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"31441dd","dashboard":"31441dd","lab-api":"31441dd","lab-sync":"31441dd","research":"31441dd","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":71.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":4755},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":246581},{"commit":null,"cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":18,"service":"dashboard","state":"running","uptime_s":4798},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":246581},{"commit":null,"cpu_pct":8.1,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":382.9,"restarts":1,"service":"harvester","state":"running","uptime_s":5508},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":5,"service":"lab-api","state":"running","uptime_s":4758},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.5,"restarts":6,"service":"lab-sync","state":"running","uptime_s":4804},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":205.6,"restarts":6,"service":"research","state":"running","uptime_s":4760},{"commit":"a21d6984b525","cpu_pct":0.77,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.6,"restarts":0,"service":"trader","state":"running","uptime_s":83365}],"cron":{"lab_ops":{"at":"2026-10-21T12:54:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T12:55:04+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-21T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T12:55:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T12:54:41+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
