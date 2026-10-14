# VPS · 2026-10-14 00:31 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 31 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 5h · restarts 0 · CPU 4.1% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 27 MiB of 320 MiB (8%)
- **harvester** running · up 2h 17m · restarts 0 · CPU 9.9% · mem 604 MiB of 1024 MiB (59%)
- **lab-api** running (healthy) · up 10m · restarts 25 · CPU 0.3% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 31 · CPU 0.0% · mem 76 MiB of 256 MiB (30%)
- **research** running · up 6m · restarts 32 · CPU 391.6% · mem 2009 MiB of 5632 MiB (36%)
- **trader** running (healthy) · up 22m · restarts 0 · CPU 0.6% · mem 56 MiB of 256 MiB (22%)

## Disk
- data/: 5.22 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 07bb676 (code aeefef8) · behind main 0 (as of the last fetch) · 15 changed tracked file(s)
- last fetch 10-14 00:30 UTC (0m ago) · HEAD last moved 10-14 00:20 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer aeefef8 · dashboard 7d3ab9f · lab-api aeefef8 · lab-sync aeefef8 · research aeefef8 · trader 2889125 · main's code aeefef8

## Cron
- lab_ops: last 10-14 00:30 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 00:30 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-14 00:08 UTC (22m ago), exit 0, 71.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 00:30 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 68ffc340e8a7 · Lab 68ffc340e8a7 · the same

## Research
- ON (default: default on) · queue 289 task(s), about 0.1 h · status 10-14 00:30 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T00:31:04+00:00","checkout":{"behind":0,"branch":"main","changed":15,"code_commit":"aeefef8","commit":"07bb676","head_moved":"2026-10-14T00:20:29+00:00","last_fetch":"2026-10-14T00:30:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"aeefef8","dashboard":"7d3ab9f","lab-api":"aeefef8","lab-sync":"aeefef8","research":"aeefef8","trader":"2889125"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":31,"service":"analyzer","state":"running","uptime_s":518},{"commit":null,"cpu_pct":4.13,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":277994},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":27.2,"restarts":0,"service":"db","state":"running","uptime_s":191981},{"commit":null,"cpu_pct":9.94,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":603.6,"restarts":0,"service":"harvester","state":"running","uptime_s":8271},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.3,"restarts":25,"service":"lab-api","state":"running","uptime_s":635},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":75.9,"restarts":31,"service":"lab-sync","state":"running","uptime_s":645},{"commit":null,"cpu_pct":391.56,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2009.1,"restarts":32,"service":"research","state":"running","uptime_s":372},{"commit":"288912543a56","cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":55.8,"restarts":0,"service":"trader","state":"running","uptime_s":1372}],"cron":{"lab_ops":{"at":"2026-10-14T00:30:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T00:30:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-14T00:08:12+00:00","exit":0,"seconds":71.4}},"disk":{"data_gb":5.22,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":289,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T00:30:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"68ffc340e8a7","bundle_pending":null,"lab_bundle":"68ffc340e8a7","last_ok":"2026-10-14T00:30:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
