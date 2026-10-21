# VPS · 2026-10-21 14:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 32m · restarts 5 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 21h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 32m · restarts 18 · CPU 0.8% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 21h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 2h 44m · restarts 1 · CPU 7.1% · mem 402 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 2h 32m · restarts 5 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 33m · restarts 6 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 2h 32m · restarts 6 · CPU 0.0% · mem 236 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.2% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 404628f (code 31441dd) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 14:07 UTC (0m ago) · HEAD last moved 10-21 13:56 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 31441dd · dashboard 31441dd · lab-api 31441dd · lab-sync 31441dd · research 31441dd · trader a21d698 · main's code 31441dd

## Cron
- lab_ops: last 10-21 14:07 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-21 14:05 UTC (2m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-21 14:07 UTC (1m ago), exit 0, 0.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 14:07 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 14:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T14:08:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"31441dd","commit":"404628f","head_moved":"2026-10-21T13:56:15+00:00","last_fetch":"2026-10-21T14:07:54+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"31441dd","dashboard":"31441dd","lab-api":"31441dd","lab-sync":"31441dd","research":"31441dd","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":71.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":9133},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":250959},{"commit":null,"cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":18,"service":"dashboard","state":"running","uptime_s":9177},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.4,"restarts":0,"service":"db","state":"running","uptime_s":250959},{"commit":null,"cpu_pct":7.11,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":402.3,"restarts":1,"service":"harvester","state":"running","uptime_s":9887},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":9136},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.7,"restarts":6,"service":"lab-sync","state":"running","uptime_s":9183},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":235.7,"restarts":6,"service":"research","state":"running","uptime_s":9139},{"commit":"a21d6984b525","cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.8,"restarts":0,"service":"trader","state":"running","uptime_s":87743}],"cron":{"lab_ops":{"at":"2026-10-21T14:07:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-21T14:05:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-21T14:07:02+00:00","exit":0,"seconds":0.5}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T14:07:27+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T14:07:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
