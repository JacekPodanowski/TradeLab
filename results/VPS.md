# VPS · 2026-10-22 00:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 21m · restarts 8 · CPU 0.0% · mem 162 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 3d 8h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 21m · restarts 21 · CPU 0.4% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 28m · restarts 6 · CPU 6.6% · mem 445 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 6h 21m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 6h 21m · restarts 9 · CPU 79.0% · mem 127 MiB of 256 MiB (50%)
- **research** running · up 6h 20m · restarts 9 · CPU 0.0% · mem 309 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 0.4% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ 28736bb (code b296461) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-22 00:52 UTC (-1m ago) · HEAD last moved 10-22 00:47 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer b296461 · dashboard b296461 · lab-api b296461 · lab-sync b296461 · research b296461 · trader a21d698 · main's code b296461

## Cron
- lab_ops: last 10-22 00:51 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 00:50 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-22 00:07 UTC (44m ago), exit 0, 4.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 00:52 UTC (-1m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader f13ef1828d18 · Lab f13ef1828d18 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 00:51 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T00:52:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"b296461","commit":"28736bb","head_moved":"2026-10-22T00:47:50+00:00","last_fetch":"2026-10-22T00:52:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b296461","dashboard":"b296461","lab-api":"b296461","lab-sync":"b296461","research":"b296461","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":161.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":22872},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":289599},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":21,"service":"dashboard","state":"running","uptime_s":22885},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":289599},{"commit":null,"cpu_pct":6.61,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":444.6,"restarts":6,"service":"harvester","state":"running","uptime_s":8901},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":22901},{"commit":null,"cpu_pct":78.96,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.9,"restarts":9,"service":"lab-sync","state":"running","uptime_s":22911},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":308.8,"restarts":9,"service":"research","state":"running","uptime_s":22820},{"commit":"a21d6984b525","cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":126383}],"cron":{"lab_ops":{"at":"2026-10-22T00:51:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T00:50:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-22T00:07:05+00:00","exit":0,"seconds":4.6}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T00:51:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f13ef1828d18","bundle_pending":null,"lab_bundle":"f13ef1828d18","last_ok":"2026-10-22T00:52:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
