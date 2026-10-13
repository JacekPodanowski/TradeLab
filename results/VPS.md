# VPS · 2026-10-13 18:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 17m · restarts 30 · CPU 0.0% · mem 354 MiB of 768 MiB (46%)
- **autoheal** running (healthy) · up 2d 23h · restarts 0 · CPU 4.9% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 23h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 41m · restarts 8 · CPU 4.0% · mem 382 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 5h 18m · restarts 24 · CPU 1.6% · mem 111 MiB of 256 MiB (43%)
- **lab-sync** running · up 5h 18m · restarts 30 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 5h 18m · restarts 31 · CPU 0.0% · mem 192 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1d 15h · restarts 0 · CPU 0.4% · mem 79 MiB of 256 MiB (31%)

## Disk
- data/: 5.22 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.5 of 95.8 GB used

## Checkout
- main @ 692fdb9 (code 039ff21) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-13 18:49 UTC (0m ago) · HEAD last moved 10-13 18:42 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 039ff21 · dashboard 7d3ab9f · lab-api 039ff21 · lab-sync 039ff21 · research 039ff21 · trader 1a80d4c · main's code 039ff21

## Cron
- lab_ops: last 10-13 18:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 18:50 UTC (0m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-13 18:07 UTC (42m ago), exit 0, 5.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 18:49 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 8af155e0ab28 · Lab 8af155e0ab28 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 18:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-13T18:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"039ff21","commit":"692fdb9","head_moved":"2026-10-13T18:42:43+00:00","last_fetch":"2026-10-13T18:49:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"039ff21","dashboard":"7d3ab9f","lab-api":"039ff21","lab-sync":"039ff21","research":"039ff21","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":354.1,"restarts":30,"service":"analyzer","state":"running","uptime_s":19048},{"commit":null,"cpu_pct":4.91,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":257533},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.8,"restarts":0,"service":"db","state":"running","uptime_s":171520},{"commit":null,"cpu_pct":4.04,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":382.2,"restarts":8,"service":"harvester","state":"running","uptime_s":2469},{"commit":null,"cpu_pct":1.62,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":111.2,"restarts":24,"service":"lab-api","state":"running","uptime_s":19091},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.2,"restarts":30,"service":"lab-sync","state":"running","uptime_s":19121},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":192.5,"restarts":31,"service":"research","state":"running","uptime_s":19119},{"commit":"1a80d4ccc6b8","cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":79.3,"restarts":0,"service":"trader","state":"running","uptime_s":142908}],"cron":{"lab_ops":{"at":"2026-10-13T18:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T18:50:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-13T18:07:06+00:00","exit":0,"seconds":5.2}},"disk":{"data_gb":5.22,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.5},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T18:49:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8af155e0ab28","bundle_pending":null,"lab_bundle":"8af155e0ab28","last_ok":"2026-10-13T18:49:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
