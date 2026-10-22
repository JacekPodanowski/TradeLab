# VPS · 2026-10-22 01:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 16m · restarts 8 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 16m · restarts 21 · CPU 1.0% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 9h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 23m · restarts 6 · CPU 123.0% · mem 455 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 7h 16m · restarts 8 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 7h 16m · restarts 9 · CPU 82.9% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 7h 15m · restarts 9 · CPU 116.5% · mem 812 MiB of 5632 MiB (14%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ d2b6754 (code b296461) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-22 01:46 UTC (1m ago) · HEAD last moved 10-22 01:34 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-22 01:46 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 01:45 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-22 01:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 01:47 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader c6eda919d212 · Lab 5ed0fd56e5e4 · **DIFFERENT**

## Research
- ON (default: default on) · queue 25 task(s), about 0.0 h · status 10-22 01:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T01:47:03+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"b296461","commit":"d2b6754","head_moved":"2026-10-22T01:34:30+00:00","last_fetch":"2026-10-22T01:46:03+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":160.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":26172},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":292899},{"commit":null,"cpu_pct":1.04,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":21,"service":"dashboard","state":"running","uptime_s":26186},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":292899},{"commit":null,"cpu_pct":123.04,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":455.4,"restarts":6,"service":"harvester","state":"running","uptime_s":12201},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":26202},{"commit":null,"cpu_pct":82.91,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.5,"restarts":9,"service":"lab-sync","state":"running","uptime_s":26212},{"commit":null,"cpu_pct":116.55,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":812.0,"restarts":9,"service":"research","state":"running","uptime_s":26121},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":129684}],"cron":{"lab_ops":{"at":"2026-10-22T01:46:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T01:45:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-22T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":25,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T01:46:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c6eda919d212","bundle_pending":null,"lab_bundle":"5ed0fd56e5e4","last_ok":"2026-10-22T01:47:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
