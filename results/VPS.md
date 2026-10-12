# VPS · 2026-10-12 00:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 18 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5h 17m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 15h 13m · restarts 0 · CPU 84.4% · mem 597 MiB of 1024 MiB (58%)
- **lab-api** running (healthy) · up 9m · restarts 12 · CPU 1.0% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 10m · restarts 18 · CPU 0.1% · mem 64 MiB of 256 MiB (25%)
- **research** running · up 9m · restarts 19 · CPU 1.3% · mem 334 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 20m · restarts 0 · CPU 0.8% · mem 77 MiB of 256 MiB (30%)

## Disk
- data/: 3.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 20.0 of 95.8 GB used

## Checkout
- main @ ed8e3d4 (code 1031cd8) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-12 00:28 UTC (0m ago) · HEAD last moved 10-12 00:21 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 1031cd8 · dashboard 7d3ab9f · lab-api 1031cd8 · lab-sync 1031cd8 · research 1031cd8 · trader 3a98a65 · main's code 1031cd8

## Cron
- lab_ops: last 10-12 00:28 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-12 00:25 UTC (3m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-12 00:08 UTC (20m ago), exit 0, 79.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 00:28 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader b97568c95ae4 · Lab b97568c95ae4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 00:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 00:19:06 UTC (1×): `<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl`

```json vps-facts
{"at":"2026-10-12T00:29:02+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"1031cd8","commit":"ed8e3d4","head_moved":"2026-10-12T00:21:58+00:00","last_fetch":"2026-10-12T00:28:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1031cd8","dashboard":"7d3ab9f","lab-api":"1031cd8","lab-sync":"1031cd8","research":"1031cd8","trader":"3a98a65"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":18,"service":"analyzer","state":"running","uptime_s":488},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":105072},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":19059},{"commit":null,"cpu_pct":84.41,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":597.2,"restarts":0,"service":"harvester","state":"running","uptime_s":54801},{"commit":null,"cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":12,"service":"lab-api","state":"running","uptime_s":580},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":64.4,"restarts":18,"service":"lab-sync","state":"running","uptime_s":615},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":333.7,"restarts":19,"service":"research","state":"running","uptime_s":596},{"commit":"3a98a6548f4c","cpu_pct":0.8,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.1,"restarts":0,"service":"trader","state":"running","uptime_s":1242}],"cron":{"lab_ops":{"at":"2026-10-12T00:28:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-12T00:25:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-12T00:08:21+00:00","exit":0,"seconds":79.5}},"disk":{"data_gb":3.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":20.0},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 00:19:06","line":"<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T00:28:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b97568c95ae4","bundle_pending":null,"lab_bundle":"b97568c95ae4","last_ok":"2026-10-12T00:28:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
