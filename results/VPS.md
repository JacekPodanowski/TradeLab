# VPS · 2026-10-22 00:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 37m · restarts 8 · CPU 0.0% · mem 163 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 7h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 37m · restarts 21 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 7h · restarts 0 · CPU 0.7% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 44m · restarts 6 · CPU 58.5% · mem 492 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 5h 37m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 37m · restarts 9 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 5h 36m · restarts 9 · CPU 0.0% · mem 356 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ 634532c (code b296461) · behind main 0 (as of the last fetch) · 18 changed tracked file(s)
- last fetch 10-22 00:07 UTC (0m ago) · HEAD last moved 10-22 00:00 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-22 00:07 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 00:05 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-22 00:07 UTC (0m ago), exit 0, 4.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 00:07 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 20907861d932 · Lab 20907861d932 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 00:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T00:08:03+00:00","checkout":{"behind":0,"branch":"main","changed":18,"code_commit":"b296461","commit":"634532c","head_moved":"2026-10-22T00:00:34+00:00","last_fetch":"2026-10-22T00:07:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":162.9,"restarts":8,"service":"analyzer","state":"running","uptime_s":20233},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":286960},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":21,"service":"dashboard","state":"running","uptime_s":20246},{"commit":null,"cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":286960},{"commit":null,"cpu_pct":58.51,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":492.3,"restarts":6,"service":"harvester","state":"running","uptime_s":6262},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":20262},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":20272},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":356.5,"restarts":9,"service":"research","state":"running","uptime_s":20181},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":123744}],"cron":{"lab_ops":{"at":"2026-10-22T00:07:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T00:05:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-22T00:07:05+00:00","exit":0,"seconds":4.6}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T00:07:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"20907861d932","bundle_pending":null,"lab_bundle":"20907861d932","last_ok":"2026-10-22T00:07:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
