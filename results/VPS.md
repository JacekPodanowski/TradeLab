# VPS · 2026-10-14 01:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 41m · restarts 31 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 3d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 2h 50m · restarts 0 · CPU 0.0% · mem 28 MiB of 1024 MiB (3%)
- **lab-api** running (healthy) · up 43m · restarts 25 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 31 · CPU 0.0% · mem 89 MiB of 256 MiB (35%)
- **research** running · up 39m · restarts 32 · CPU 348.7% · mem 4805 MiB of 5632 MiB (85%)
- **trader** running (healthy) · up 55m · restarts 0 · CPU 0.3% · mem 78 MiB of 256 MiB (30%)

## Disk
- data/: 5.22 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.7 of 95.8 GB used

## Checkout
- main @ 611c5c7 (code aeefef8) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-14 01:03 UTC (0m ago) · HEAD last moved 10-14 00:51 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer aeefef8 · dashboard 7d3ab9f · lab-api aeefef8 · lab-sync aeefef8 · research aeefef8 · trader 2889125 · main's code aeefef8

## Cron
- lab_ops: last 10-14 01:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-14 01:00 UTC (4m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-14 00:08 UTC (55m ago), exit 0, 71.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-14 01:03 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 61785b40417c · Lab 61785b40417c · the same

## Research
- ON (default: default on) · queue 17 task(s), about 0.0 h · status 10-14 01:04 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:27:18 UTC (22×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-14T01:04:02+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"aeefef8","commit":"611c5c7","head_moved":"2026-10-14T00:51:51+00:00","last_fetch":"2026-10-14T01:03:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"aeefef8","dashboard":"7d3ab9f","lab-api":"aeefef8","lab-sync":"aeefef8","research":"aeefef8","trader":"2889125"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.2,"restarts":31,"service":"analyzer","state":"running","uptime_s":2495},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":279972},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.4,"restarts":0,"service":"db","state":"running","uptime_s":193958},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":28.1,"restarts":0,"service":"harvester","state":"running","uptime_s":10249},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.1,"restarts":25,"service":"lab-api","state":"running","uptime_s":2613},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.0,"restarts":31,"service":"lab-sync","state":"running","uptime_s":2623},{"commit":null,"cpu_pct":348.68,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":4804.6,"restarts":32,"service":"research","state":"running","uptime_s":2349},{"commit":"288912543a56","cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.8,"restarts":0,"service":"trader","state":"running","uptime_s":3350}],"cron":{"lab_ops":{"at":"2026-10-14T01:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-14T01:00:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-14T00:08:12+00:00","exit":0,"seconds":71.4}},"disk":{"data_gb":5.22,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.7},"errors":{"tradelab-research":{"count":22,"last":"2026-10-13 13:27:18","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":17,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-14T01:04:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"61785b40417c","bundle_pending":null,"lab_bundle":"61785b40417c","last_ok":"2026-10-14T01:03:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
