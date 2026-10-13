# VPS · 2026-10-13 13:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 48m · restarts 28 · CPU 0.0% · mem 462 MiB of 768 MiB (60%)
- **autoheal** running (healthy) · up 2d 17h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 17h · restarts 0 · CPU 0.0% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 14h 14m · restarts 5 · CPU 120.4% · mem 668 MiB of 1024 MiB (65%)
- **lab-api** running (healthy) · up 11h 51m · restarts 22 · CPU 7.9% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 11h 52m · restarts 28 · CPU 118.5% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 11h 51m · restarts 29 · CPU 0.2% · mem 1082 MiB of 5632 MiB (19%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 1.7% · mem 77 MiB of 256 MiB (30%)

## Disk
- data/: 5.2 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ c88e9e4 (code 3029cde) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-13 13:09 UTC (0m ago) · HEAD last moved 10-13 12:59 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 13:09 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-13 13:10 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-13 13:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 13:10 UTC (-1m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 8af155e0ab28 · Lab 8af155e0ab28 · the same

## Research
- ON (default: default on) · queue 51 task(s), about 0.0 h · status 10-13 13:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 13:06:03 UTC (16×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-13T13:10:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"3029cde","commit":"c88e9e4","head_moved":"2026-10-13T12:59:44+00:00","last_fetch":"2026-10-13T13:09:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":461.8,"restarts":28,"service":"analyzer","state":"running","uptime_s":42528},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":237133},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.9,"restarts":0,"service":"db","state":"running","uptime_s":151120},{"commit":null,"cpu_pct":120.39,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":668.1,"restarts":5,"service":"harvester","state":"running","uptime_s":51251},{"commit":null,"cpu_pct":7.86,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":22,"service":"lab-api","state":"running","uptime_s":42713},{"commit":null,"cpu_pct":118.47,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.0,"restarts":28,"service":"lab-sync","state":"running","uptime_s":42738},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1082.4,"restarts":29,"service":"research","state":"running","uptime_s":42695},{"commit":"1a80d4ccc6b8","cpu_pct":1.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.7,"restarts":0,"service":"trader","state":"running","uptime_s":122508}],"cron":{"lab_ops":{"at":"2026-10-13T13:09:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-13T13:10:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-13T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.2,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{"tradelab-research":{"count":16,"last":"2026-10-13 13:06:03","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":0.0,"queue_tasks":51,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T13:09:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8af155e0ab28","bundle_pending":null,"lab_bundle":"8af155e0ab28","last_ok":"2026-10-13T13:10:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
