# VPS · 2026-10-21 23:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 26m · restarts 8 · CPU 0.0% · mem 163 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 7h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 26m · restarts 21 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 7h · restarts 0 · CPU 0.7% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 33m · restarts 6 · CPU 2.0% · mem 392 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 5h 26m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 26m · restarts 9 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 5h 25m · restarts 9 · CPU 0.0% · mem 302 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 1.8% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ ec2837c (code b296461) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 23:57 UTC (-1m ago) · HEAD last moved 10-21 23:45 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-21 23:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 23:55 UTC (1m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-21 23:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 23:57 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 23:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T23:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b296461","commit":"ec2837c","head_moved":"2026-10-21T23:45:34+00:00","last_fetch":"2026-10-21T23:57:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":162.9,"restarts":8,"service":"analyzer","state":"running","uptime_s":19572},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":286299},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":21,"service":"dashboard","state":"running","uptime_s":19585},{"commit":null,"cpu_pct":0.71,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":286299},{"commit":null,"cpu_pct":2.03,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":392.2,"restarts":6,"service":"harvester","state":"running","uptime_s":5601},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":19601},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.7,"restarts":9,"service":"lab-sync","state":"running","uptime_s":19611},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":302.0,"restarts":9,"service":"research","state":"running","uptime_s":19520},{"commit":"a21d6984b525","cpu_pct":1.76,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":123083}],"cron":{"lab_ops":{"at":"2026-10-21T23:56:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T23:55:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-21T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T23:56:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T23:57:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
