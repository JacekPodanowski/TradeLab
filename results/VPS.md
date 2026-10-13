# VPS · 2026-10-13 12:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 42m · restarts 28 · CPU 0.0% · mem 478 MiB of 768 MiB (62%)
- **autoheal** running (healthy) · up 2d 16h · restarts 0 · CPU 22.8% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 16h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 13h 8m · restarts 5 · CPU 2.4% · mem 576 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 10h 45m · restarts 22 · CPU 1.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 46m · restarts 28 · CPU 0.0% · mem 106 MiB of 256 MiB (42%)
- **research** running · up 10h 45m · restarts 29 · CPU 0.0% · mem 349 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 1d 8h · restarts 0 · CPU 4.2% · mem 74 MiB of 256 MiB (29%)

## Disk
- data/: 5.19 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 3557cae (code 3029cde) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-13 12:03 UTC (0m ago) · HEAD last moved 10-13 11:57 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 12:03 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-13 12:00 UTC (4m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-13 11:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 12:03 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 52ae5e9281a3 · Lab 52ae5e9281a3 · the same

## Research
- ON (default: default on) · queue 51 task(s), about 0.0 h · status 10-13 12:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 11:59:56 UTC (2×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-13T12:04:03+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"3029cde","commit":"3557cae","head_moved":"2026-10-13T11:57:02+00:00","last_fetch":"2026-10-13T12:03:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":478.1,"restarts":28,"service":"analyzer","state":"running","uptime_s":38568},{"commit":null,"cpu_pct":22.78,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":233173},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":23.1,"restarts":0,"service":"db","state":"running","uptime_s":147160},{"commit":null,"cpu_pct":2.44,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":575.9,"restarts":5,"service":"harvester","state":"running","uptime_s":47291},{"commit":null,"cpu_pct":1.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.4,"restarts":22,"service":"lab-api","state":"running","uptime_s":38752},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.5,"restarts":28,"service":"lab-sync","state":"running","uptime_s":38778},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":348.6,"restarts":29,"service":"research","state":"running","uptime_s":38735},{"commit":"1a80d4ccc6b8","cpu_pct":4.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.7,"restarts":0,"service":"trader","state":"running","uptime_s":118548}],"cron":{"lab_ops":{"at":"2026-10-13T12:03:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-13T12:00:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-13T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.19,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{"tradelab-research":{"count":2,"last":"2026-10-13 11:59:56","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":0.0,"queue_tasks":51,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T12:04:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"52ae5e9281a3","bundle_pending":null,"lab_bundle":"52ae5e9281a3","last_ok":"2026-10-13T12:03:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
