# VPS · 2026-10-12 00:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19m · restarts 18 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5h 28m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 15h 24m · restarts 0 · CPU 0.0% · mem 168 MiB of 1024 MiB (16%)
- **lab-api** running (healthy) · up 20m · restarts 12 · CPU 5.3% · mem 75 MiB of 256 MiB (29%)
- **lab-sync** running · up 21m · restarts 18 · CPU 0.0% · mem 65 MiB of 256 MiB (25%)
- **research** running · up 20m · restarts 19 · CPU 17.2% · mem 417 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 31m · restarts 0 · CPU 77.9% · mem 77 MiB of 256 MiB (30%)

## Disk
- data/: 3.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 20.1 of 95.8 GB used

## Checkout
- main @ f35aacb (code 1031cd8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 00:39 UTC (0m ago) · HEAD last moved 10-12 00:34 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 1031cd8 · dashboard 7d3ab9f · lab-api 1031cd8 · lab-sync 1031cd8 · research 1031cd8 · trader 3a98a65 · main's code 1031cd8

## Cron
- lab_ops: last 10-12 00:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 00:40 UTC (0m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-12 00:08 UTC (31m ago), exit 0, 79.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 00:39 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 053eca5e6f03 · Lab 053eca5e6f03 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 00:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 00:19:06 UTC (1×): `<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl`

```json vps-facts
{"at":"2026-10-12T00:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"1031cd8","commit":"f35aacb","head_moved":"2026-10-12T00:34:22+00:00","last_fetch":"2026-10-12T00:39:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1031cd8","dashboard":"7d3ab9f","lab-api":"1031cd8","lab-sync":"1031cd8","research":"1031cd8","trader":"3a98a65"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":18,"service":"analyzer","state":"running","uptime_s":1148},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":105732},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":19719},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":168.1,"restarts":0,"service":"harvester","state":"running","uptime_s":55461},{"commit":null,"cpu_pct":5.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.1,"restarts":12,"service":"lab-api","state":"running","uptime_s":1240},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":64.7,"restarts":18,"service":"lab-sync","state":"running","uptime_s":1275},{"commit":null,"cpu_pct":17.22,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":416.9,"restarts":19,"service":"research","state":"running","uptime_s":1256},{"commit":"3a98a6548f4c","cpu_pct":77.9,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.3,"restarts":0,"service":"trader","state":"running","uptime_s":1903}],"cron":{"lab_ops":{"at":"2026-10-12T00:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T00:40:03+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-12T00:08:21+00:00","exit":0,"seconds":79.5}},"disk":{"data_gb":3.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":20.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 00:19:06","line":"<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T00:39:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"053eca5e6f03","bundle_pending":null,"lab_bundle":"053eca5e6f03","last_ok":"2026-10-12T00:39:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
