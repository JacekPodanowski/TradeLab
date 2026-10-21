# VPS · 2026-10-21 14:19 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 43m · restarts 5 · CPU 0.0% · mem 72 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 43m · restarts 18 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 21h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 55m · restarts 1 · CPU 4.3% · mem 391 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 2h 43m · restarts 5 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 44m · restarts 6 · CPU 0.0% · mem 103 MiB of 256 MiB (40%)
- **research** running · up 2h 43m · restarts 6 · CPU 0.1% · mem 240 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.4% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 27c6c0b (code 31441dd) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-21 14:18 UTC (0m ago) · HEAD last moved 10-21 14:12 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 31441dd · dashboard 31441dd · lab-api 31441dd · lab-sync 31441dd · research 31441dd · trader a21d698 · main's code 31441dd

## Cron
- lab_ops: last 10-21 14:18 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 10-21 14:15 UTC (4m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-21 14:07 UTC (12m ago), exit 0, 0.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 14:18 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 14:18 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T14:19:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"31441dd","commit":"27c6c0b","head_moved":"2026-10-21T14:12:08+00:00","last_fetch":"2026-10-21T14:18:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"31441dd","dashboard":"31441dd","lab-api":"31441dd","lab-sync":"31441dd","research":"31441dd","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":71.5,"restarts":5,"service":"analyzer","state":"running","uptime_s":9794},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":251620},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":18,"service":"dashboard","state":"running","uptime_s":9838},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.6,"restarts":0,"service":"db","state":"running","uptime_s":251620},{"commit":null,"cpu_pct":4.3,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":390.9,"restarts":1,"service":"harvester","state":"running","uptime_s":10548},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":5,"service":"lab-api","state":"running","uptime_s":9797},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.6,"restarts":6,"service":"lab-sync","state":"running","uptime_s":9844},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":240.0,"restarts":6,"service":"research","state":"running","uptime_s":9800},{"commit":"a21d6984b525","cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.6,"restarts":0,"service":"trader","state":"running","uptime_s":88405}],"cron":{"lab_ops":{"at":"2026-10-21T14:18:02+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-21T14:15:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-21T14:07:02+00:00","exit":0,"seconds":0.5}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T14:18:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T14:18:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
