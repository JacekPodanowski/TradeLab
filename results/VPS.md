# VPS · 2026-10-14 01:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 52m · restarts 31 · CPU 0.0% · mem 9 MiB of 768 MiB (1%)
- **autoheal** running (healthy) · up 3d 5h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (1%)
- **db** running (healthy) · up 2d 6h · restarts 0 · CPU 1.2% · mem 19 MiB of 320 MiB (6%)
- **harvester** running · up 3h 1m · restarts 0 · CPU 67.7% · mem 476 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 54m · restarts 25 · CPU 0.2% · mem 46 MiB of 256 MiB (18%)
- **lab-sync** running · up 54m · restarts 31 · CPU 0.0% · mem 86 MiB of 256 MiB (33%)
- **research** running · up 50m · restarts 32 · CPU 366.6% · mem 3919 MiB of 5632 MiB (70%)
- **trader** running (healthy) · up 6m · restarts 0 · CPU 8.1% · mem 55 MiB of 256 MiB (22%)

## Disk
- data/: 5.22 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ e07c3f0 (code aeefef8) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-14 01:14 UTC (0m ago) · HEAD last moved 10-14 01:07 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer aeefef8 · dashboard 7d3ab9f · lab-api aeefef8 · lab-sync aeefef8 · research aeefef8 · trader 611c5c7 · main's code aeefef8

## Cron
- lab_ops: last 10-14 01:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 01:15 UTC (0m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-14 01:08 UTC (6m ago), exit 0, 81.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 01:14 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader e3f54d96e5e0 · Lab e3f54d96e5e0 · the same

## Research
- ON (default: default on) · queue 118 task(s), about 0.0 h · status 10-14 01:15 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T01:15:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"aeefef8","commit":"e07c3f0","head_moved":"2026-10-14T01:07:31+00:00","last_fetch":"2026-10-14T01:14:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"aeefef8","dashboard":"7d3ab9f","lab-api":"aeefef8","lab-sync":"aeefef8","research":"aeefef8","trader":"611c5c7"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":9.4,"restarts":31,"service":"analyzer","state":"running","uptime_s":3156},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":280632},{"commit":null,"cpu_pct":1.18,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":18.8,"restarts":0,"service":"db","state":"running","uptime_s":194619},{"commit":null,"cpu_pct":67.7,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":476.5,"restarts":0,"service":"harvester","state":"running","uptime_s":10909},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":45.6,"restarts":25,"service":"lab-api","state":"running","uptime_s":3273},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.7,"restarts":31,"service":"lab-sync","state":"running","uptime_s":3283},{"commit":null,"cpu_pct":366.6,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3918.8,"restarts":32,"service":"research","state":"running","uptime_s":3010},{"commit":"611c5c7eff18","cpu_pct":8.07,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":55.4,"restarts":0,"service":"trader","state":"running","uptime_s":399}],"cron":{"lab_ops":{"at":"2026-10-14T01:14:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T01:15:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-14T01:08:23+00:00","exit":0,"seconds":81.3}},"disk":{"data_gb":5.22,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":118,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T01:15:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e3f54d96e5e0","bundle_pending":null,"lab_bundle":"e3f54d96e5e0","last_ok":"2026-10-14T01:14:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
