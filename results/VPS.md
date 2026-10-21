# VPS · 2026-10-21 18:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22m · restarts 8 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 22m · restarts 21 · CPU 0.2% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 2h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 29m · restarts 4 · CPU 1.6% · mem 391 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 22m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 22m · restarts 9 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 21m · restarts 9 · CPU 100.8% · mem 413 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 1d 5h · restarts 0 · CPU 0.4% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 0167d6c (code b296461) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 18:52 UTC (0m ago) · HEAD last moved 10-21 18:45 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-21 18:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 18:50 UTC (3m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-21 18:07 UTC (45m ago), exit 0, 4.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 18:52 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 18:51 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T18:53:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b296461","commit":"0167d6c","head_moved":"2026-10-21T18:45:57+00:00","last_fetch":"2026-10-21T18:52:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":8,"service":"analyzer","state":"running","uptime_s":1332},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":268059},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":21,"service":"dashboard","state":"running","uptime_s":1345},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.1,"restarts":0,"service":"db","state":"running","uptime_s":268059},{"commit":null,"cpu_pct":1.59,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":391.0,"restarts":4,"service":"harvester","state":"running","uptime_s":1769},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":8,"service":"lab-api","state":"running","uptime_s":1361},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":1371},{"commit":null,"cpu_pct":100.77,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":412.6,"restarts":9,"service":"research","state":"running","uptime_s":1280},{"commit":"a21d6984b525","cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.6,"restarts":0,"service":"trader","state":"running","uptime_s":104843}],"cron":{"lab_ops":{"at":"2026-10-21T18:52:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T18:50:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-21T18:07:06+00:00","exit":0,"seconds":4.1}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T18:51:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T18:52:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
