# VPS · 2026-10-21 19:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 44m · restarts 8 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 2h · restarts 0 · CPU 4.2% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 44m · restarts 21 · CPU 0.3% · mem 65 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 2h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 51m · restarts 4 · CPU 4.8% · mem 388 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 44m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 44m · restarts 9 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 43m · restarts 9 · CPU 0.0% · mem 195 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1d 5h · restarts 0 · CPU 79.0% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.25 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ f980d0b (code b296461) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-21 19:14 UTC (0m ago) · HEAD last moved 10-21 19:01 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-21 19:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 19:15 UTC (0m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-21 19:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 19:14 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 305445237351 · Lab 305445237351 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 19:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T19:15:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"b296461","commit":"f980d0b","head_moved":"2026-10-21T19:01:35+00:00","last_fetch":"2026-10-21T19:14:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":8,"service":"analyzer","state":"running","uptime_s":2652},{"commit":null,"cpu_pct":4.18,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":269379},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.3,"restarts":21,"service":"dashboard","state":"running","uptime_s":2666},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.1,"restarts":0,"service":"db","state":"running","uptime_s":269379},{"commit":null,"cpu_pct":4.77,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":387.5,"restarts":4,"service":"harvester","state":"running","uptime_s":3089},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":8,"service":"lab-api","state":"running","uptime_s":2682},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.9,"restarts":9,"service":"lab-sync","state":"running","uptime_s":2691},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":194.6,"restarts":9,"service":"research","state":"running","uptime_s":2601},{"commit":"a21d6984b525","cpu_pct":79.04,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.6,"restarts":0,"service":"trader","state":"running","uptime_s":106164}],"cron":{"lab_ops":{"at":"2026-10-21T19:14:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T19:15:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-21T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.25,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T19:14:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"305445237351","bundle_pending":null,"lab_bundle":"305445237351","last_ok":"2026-10-21T19:14:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
