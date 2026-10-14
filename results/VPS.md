# VPS · 2026-10-14 04:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 39m · restarts 32 · CPU 0.0% · mem 394 MiB of 768 MiB (51%)
- **autoheal** running (healthy) · up 3d 8h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 8h · restarts 0 · CPU 0.0% · mem 28 MiB of 320 MiB (9%)
- **harvester** running · up 1h 50m · restarts 1 · CPU 88.2% · mem 489 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 2h 43m · restarts 26 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 43m · restarts 32 · CPU 0.0% · mem 100 MiB of 256 MiB (39%)
- **research** running · up 2h 33m · restarts 33 · CPU 106.1% · mem 381 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 53m · restarts 0 · CPU 1.4% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 5.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.1 of 95.8 GB used

## Checkout
- main @ d7e9509 (code 197f6ef) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-14 04:01 UTC (0m ago) · HEAD last moved 10-14 03:54 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader a21d698 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 04:01 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-14 04:00 UTC (1m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-14 03:08 UTC (53m ago), exit 0, 80.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 04:01 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader bb1f6916b596 · Lab bb1f6916b596 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-14 04:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T04:02:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"197f6ef","commit":"d7e9509","head_moved":"2026-10-14T03:54:43+00:00","last_fetch":"2026-10-14T04:01:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":394.5,"restarts":32,"service":"analyzer","state":"running","uptime_s":9568},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":290652},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.7,"restarts":0,"service":"db","state":"running","uptime_s":204639},{"commit":null,"cpu_pct":88.25,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":489.1,"restarts":1,"service":"harvester","state":"running","uptime_s":6638},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.8,"restarts":26,"service":"lab-api","state":"running","uptime_s":9802},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":100.4,"restarts":32,"service":"lab-sync","state":"running","uptime_s":9837},{"commit":null,"cpu_pct":106.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":380.9,"restarts":33,"service":"research","state":"running","uptime_s":9218},{"commit":"a21d6984b525","cpu_pct":1.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":0,"service":"trader","state":"running","uptime_s":3220}],"cron":{"lab_ops":{"at":"2026-10-14T04:01:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-14T04:00:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-14T03:08:22+00:00","exit":0,"seconds":80.3}},"disk":{"data_gb":5.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.1},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T04:01:21+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bb1f6916b596","bundle_pending":null,"lab_bundle":"bb1f6916b596","last_ok":"2026-10-14T04:01:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
