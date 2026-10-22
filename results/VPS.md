# VPS · 2026-10-22 01:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 43m · restarts 8 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 8h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 43m · restarts 21 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 8h · restarts 0 · CPU 4.6% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 50m · restarts 6 · CPU 66.8% · mem 515 MiB of 1024 MiB (50%)
- **lab-api** running (healthy) · up 6h 43m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 6h 43m · restarts 9 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 6h 42m · restarts 9 · CPU 99.3% · mem 565 MiB of 5632 MiB (10%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ aa3b131 (code b296461) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-22 01:13 UTC (0m ago) · HEAD last moved 10-22 01:02 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-22 01:13 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 01:10 UTC (3m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-22 01:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 01:13 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader f13ef1828d18 · Lab f13ef1828d18 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 01:13 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T01:14:04+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"b296461","commit":"aa3b131","head_moved":"2026-10-22T01:02:54+00:00","last_fetch":"2026-10-22T01:13:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":160.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":24193},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":290920},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":21,"service":"dashboard","state":"running","uptime_s":24207},{"commit":null,"cpu_pct":4.62,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":290920},{"commit":null,"cpu_pct":66.85,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":514.8,"restarts":6,"service":"harvester","state":"running","uptime_s":10222},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":24223},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.3,"restarts":9,"service":"lab-sync","state":"running","uptime_s":24232},{"commit":null,"cpu_pct":99.31,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":565.3,"restarts":9,"service":"research","state":"running","uptime_s":24142},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":127705}],"cron":{"lab_ops":{"at":"2026-10-22T01:13:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T01:10:05+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-22T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T01:13:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f13ef1828d18","bundle_pending":null,"lab_bundle":"f13ef1828d18","last_ok":"2026-10-22T01:13:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
