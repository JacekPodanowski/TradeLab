# VPS · 2026-10-12 01:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 20 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 5h · restarts 0 · CPU 8.4% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 6h 4m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 16h 0m · restarts 0 · CPU 0.0% · mem 169 MiB of 1024 MiB (17%)
- **lab-api** running (healthy) · up 20m · restarts 14 · CPU 0.8% · mem 72 MiB of 256 MiB (28%)
- **lab-sync** running · up 21m · restarts 20 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **research** running · up 20m · restarts 21 · CPU 29.2% · mem 464 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 7m · restarts 0 · CPU 81.7% · mem 64 MiB of 256 MiB (25%)

## Disk
- data/: 3.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 20.4 of 95.8 GB used

## Checkout
- main @ 3b98ee6 (code 67a9076) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-12 01:15 UTC (0m ago) · HEAD last moved 10-12 01:10 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 67a9076 · dashboard 7d3ab9f · lab-api 67a9076 · lab-sync 67a9076 · research 67a9076 · trader 152d2c1 · main's code 67a9076

## Cron
- lab_ops: last 10-12 01:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 01:15 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-12 01:08 UTC (7m ago), exit 0, 85.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 01:15 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader cc2d1765e104 · Lab cc2d1765e104 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 01:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 00:19:06 UTC (1×): `<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl`

```json vps-facts
{"at":"2026-10-12T01:16:04+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"67a9076","commit":"3b98ee6","head_moved":"2026-10-12T01:10:27+00:00","last_fetch":"2026-10-12T01:15:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"67a9076","dashboard":"7d3ab9f","lab-api":"67a9076","lab-sync":"67a9076","research":"67a9076","trader":"152d2c1"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":20,"service":"analyzer","state":"running","uptime_s":1201},{"commit":null,"cpu_pct":8.41,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":107893},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":21880},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":169.1,"restarts":0,"service":"harvester","state":"running","uptime_s":57622},{"commit":null,"cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.1,"restarts":14,"service":"lab-api","state":"running","uptime_s":1233},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":63.6,"restarts":20,"service":"lab-sync","state":"running","uptime_s":1276},{"commit":null,"cpu_pct":29.24,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":463.8,"restarts":21,"service":"research","state":"running","uptime_s":1235},{"commit":"152d2c1b81c4","cpu_pct":81.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.0,"restarts":0,"service":"trader","state":"running","uptime_s":456}],"cron":{"lab_ops":{"at":"2026-10-12T01:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T01:15:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-12T01:08:28+00:00","exit":0,"seconds":85.8}},"disk":{"data_gb":3.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":20.4},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 00:19:06","line":"<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T01:15:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cc2d1765e104","bundle_pending":null,"lab_bundle":"cc2d1765e104","last_ok":"2026-10-12T01:15:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
