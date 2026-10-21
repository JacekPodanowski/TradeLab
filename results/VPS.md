# VPS · 2026-10-21 17:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 30m · restarts 6 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 0h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 32m · restarts 19 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 0h · restarts 0 · CPU 44.6% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 37m · restarts 3 · CPU 32.4% · mem 395 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 2h 32m · restarts 6 · CPU 4.4% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 33m · restarts 7 · CPU 0.0% · mem 109 MiB of 256 MiB (42%)
- **research** running · up 2h 32m · restarts 7 · CPU 0.1% · mem 230 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 0.4% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 1c02a09 (code 79582a7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 17:00 UTC (0m ago) · HEAD last moved 10-21 16:49 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 79582a7 · dashboard 79582a7 · lab-api 79582a7 · lab-sync 79582a7 · research 79582a7 · trader a21d698 · main's code 79582a7

## Cron
- lab_ops: last 10-21 17:00 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-21 17:00 UTC (0m ago), exit 0, 4.1 s
- trader_autodeploy: last 10-21 16:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · OFFLINE (lab-sync saw it 10-21 16:59 UTC (1m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 17:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T17:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"79582a7","commit":"1c02a09","head_moved":"2026-10-21T16:49:48+00:00","last_fetch":"2026-10-21T17:00:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"79582a7","dashboard":"79582a7","lab-api":"79582a7","lab-sync":"79582a7","research":"79582a7","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.7,"restarts":6,"service":"analyzer","state":"running","uptime_s":9006},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":261339},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":19,"service":"dashboard","state":"running","uptime_s":9157},{"commit":null,"cpu_pct":44.65,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":261339},{"commit":null,"cpu_pct":32.44,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":394.9,"restarts":3,"service":"harvester","state":"running","uptime_s":2254},{"commit":null,"cpu_pct":4.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.0,"restarts":6,"service":"lab-api","state":"running","uptime_s":9179},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.6,"restarts":7,"service":"lab-sync","state":"running","uptime_s":9182},{"commit":null,"cpu_pct":0.11,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":229.7,"restarts":7,"service":"research","state":"running","uptime_s":9141},{"commit":"a21d6984b525","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":98124}],"cron":{"lab_ops":{"at":"2026-10-21T17:00:01+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-21T17:00:05+00:00","exit":0,"seconds":4.1},"trader_autodeploy":{"at":"2026-10-21T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T17:00:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T16:59:12+00:00","mode":"<hidden>","online":false,"orders":0,"positions":16,"role":"primary"}}
```
