# VPS · 2026-10-14 02:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 38m · restarts 32 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 6h · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 3h 47m · restarts 0 · CPU 1.4% · mem 627 MiB of 1024 MiB (61%)
- **lab-api** running (healthy) · up 42m · restarts 26 · CPU 0.2% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 42m · restarts 32 · CPU 0.1% · mem 82 MiB of 256 MiB (32%)
- **research** running · up 32m · restarts 33 · CPU 101.8% · mem 3487 MiB of 5632 MiB (62%)
- **trader** running (healthy) · up 52m · restarts 0 · CPU 17.4% · mem 63 MiB of 256 MiB (25%)

## Disk
- data/: 5.27 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 73ab9c7 (code 197f6ef) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-14 02:00 UTC (0m ago) · HEAD last moved 10-14 01:49 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 197f6ef · dashboard 7d3ab9f · lab-api 197f6ef · lab-sync 197f6ef · research 197f6ef · trader 611c5c7 · main's code 197f6ef

## Cron
- lab_ops: last 10-14 02:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 02:00 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-14 01:08 UTC (52m ago), exit 0, 81.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 02:00 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 56bb85ac2547 · Lab 22cb292dea87 · **DIFFERENT**

## Research
- ON (default: default on) · queue 2 task(s), about 0.0 h · status 10-14 02:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T02:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"197f6ef","commit":"73ab9c7","head_moved":"2026-10-14T01:49:42+00:00","last_fetch":"2026-10-14T02:00:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"197f6ef","dashboard":"7d3ab9f","lab-api":"197f6ef","lab-sync":"197f6ef","research":"197f6ef","trader":"611c5c7"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":32,"service":"analyzer","state":"running","uptime_s":2308},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":283391},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.6,"restarts":0,"service":"db","state":"running","uptime_s":197378},{"commit":null,"cpu_pct":1.37,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":626.9,"restarts":0,"service":"harvester","state":"running","uptime_s":13669},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.4,"restarts":26,"service":"lab-api","state":"running","uptime_s":2541},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":81.7,"restarts":32,"service":"lab-sync","state":"running","uptime_s":2577},{"commit":null,"cpu_pct":101.79,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3486.7,"restarts":33,"service":"research","state":"running","uptime_s":1958},{"commit":"611c5c7eff18","cpu_pct":17.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.9,"restarts":0,"service":"trader","state":"running","uptime_s":3159}],"cron":{"lab_ops":{"at":"2026-10-14T02:00:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T02:00:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-14T01:08:23+00:00","exit":0,"seconds":81.3}},"disk":{"data_gb":5.27,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":2,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T02:00:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"56bb85ac2547","bundle_pending":null,"lab_bundle":"22cb292dea87","last_ok":"2026-10-14T02:00:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
