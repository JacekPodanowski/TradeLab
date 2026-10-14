# VPS · 2026-10-14 07:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 53m · restarts 32 · CPU 0.0% · mem 360 MiB of 768 MiB (47%)
- **autoheal** running (healthy) · up 3d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 12h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 55m · restarts 2 · CPU 6.2% · mem 384 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 5h 57m · restarts 26 · CPU 0.2% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 57m · restarts 32 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 5h 47m · restarts 33 · CPU 0.0% · mem 374 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 4h 7m · restarts 0 · CPU 0.5% · mem 69 MiB of 256 MiB (27%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.1 of 95.8 GB used

## Checkout
- main @ 09952bd (code 197f6ef) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 07:15 UTC (0m ago) · HEAD last moved 10-14 07:01 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 07:15 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-14 07:15 UTC (1m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-14 07:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 07:15 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader bb1f6916b596 · Lab bb1f6916b596 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 07:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T07:16:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"197f6ef","commit":"09952bd","head_moved":"2026-10-14T07:01:56+00:00","last_fetch":"2026-10-14T07:15:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":360.2,"restarts":32,"service":"analyzer","state":"running","uptime_s":21209},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":302293},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.7,"restarts":0,"service":"db","state":"running","uptime_s":216280},{"commit":null,"cpu_pct":6.18,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":383.5,"restarts":2,"service":"harvester","state":"running","uptime_s":6906},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":26,"service":"lab-api","state":"running","uptime_s":21443},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.4,"restarts":32,"service":"lab-sync","state":"running","uptime_s":21478},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":374.3,"restarts":33,"service":"research","state":"running","uptime_s":20859},{"commit":"a21d6984b525","cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.4,"restarts":0,"service":"trader","state":"running","uptime_s":14861}],"cron":{"lab_ops":{"at":"2026-10-14T07:15:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-14T07:15:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-14T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.1},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T07:15:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bb1f6916b596","bundle_pending":null,"lab_bundle":"bb1f6916b596","last_ok":"2026-10-14T07:15:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
