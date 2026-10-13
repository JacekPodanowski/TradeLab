# VPS · 2026-10-13 12:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 15m · restarts 28 · CPU 0.0% · mem 469 MiB of 768 MiB (61%)
- **autoheal** running (healthy) · up 2d 17h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 17h · restarts 0 · CPU 9.7% · mem 23 MiB of 320 MiB (7%)
- **harvester** running · up 13h 41m · restarts 5 · CPU 0.0% · mem 148 MiB of 1024 MiB (14%)
- **lab-api** running (healthy) · up 11h 18m · restarts 22 · CPU 1.0% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 11h 19m · restarts 28 · CPU 0.0% · mem 104 MiB of 256 MiB (40%)
- **research** running · up 11h 18m · restarts 29 · CPU 169.4% · mem 1145 MiB of 5632 MiB (20%)
- **trader** running (healthy) · up 1d 9h · restarts 0 · CPU 1.5% · mem 76 MiB of 256 MiB (29%)

## Disk
- data/: 5.2 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.4 of 95.8 GB used

## Checkout
- main @ 79a4565 (code 3029cde) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-13 12:36 UTC (0m ago) · HEAD last moved 10-13 12:33 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer 3029cde · dashboard 7d3ab9f · lab-api 3029cde · lab-sync 3029cde · research 3029cde · trader 1a80d4c · main's code 3029cde

## Cron
- lab_ops: last 10-13 12:36 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-13 12:35 UTC (1m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-13 12:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 12:36 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 803518fde01c · Lab 803518fde01c · the same

## Research
- ON (default: default on) · queue 363 task(s), about 0.1 h · status 10-13 12:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-13 12:34:39 UTC (9×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-10-13T12:37:02+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"3029cde","commit":"79a4565","head_moved":"2026-10-13T12:33:43+00:00","last_fetch":"2026-10-13T12:36:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"3029cde","dashboard":"7d3ab9f","lab-api":"3029cde","lab-sync":"3029cde","research":"3029cde","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":468.8,"restarts":28,"service":"analyzer","state":"running","uptime_s":40547},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":235152},{"commit":null,"cpu_pct":9.65,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.9,"restarts":0,"service":"db","state":"running","uptime_s":149138},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":148.0,"restarts":5,"service":"harvester","state":"running","uptime_s":49270},{"commit":null,"cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.0,"restarts":22,"service":"lab-api","state":"running","uptime_s":40731},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.6,"restarts":28,"service":"lab-sync","state":"running","uptime_s":40756},{"commit":null,"cpu_pct":169.42,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1144.8,"restarts":29,"service":"research","state":"running","uptime_s":40714},{"commit":"1a80d4ccc6b8","cpu_pct":1.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.5,"restarts":0,"service":"trader","state":"running","uptime_s":120527}],"cron":{"lab_ops":{"at":"2026-10-13T12:36:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-13T12:35:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-13T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.2,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.4},"errors":{"tradelab-research":{"count":9,"last":"2026-10-13 12:34:39","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/vol_regime_momentum_d1/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":363,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T12:37:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"803518fde01c","bundle_pending":null,"lab_bundle":"803518fde01c","last_ok":"2026-10-13T12:36:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
