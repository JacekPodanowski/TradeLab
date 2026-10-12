# VPS · 2026-10-12 00:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 19 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5h 42m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 15h 38m · restarts 0 · CPU 0.0% · mem 169 MiB of 1024 MiB (16%)
- **lab-api** running (healthy) · up 10m · restarts 13 · CPU 0.4% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 9m · restarts 19 · CPU 0.0% · mem 64 MiB of 256 MiB (25%)
- **research** running · up 10m · restarts 20 · CPU 5.1% · mem 409 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 45m · restarts 0 · CPU 33.3% · mem 78 MiB of 256 MiB (31%)

## Disk
- data/: 3.66 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 20.1 of 95.8 GB used

## Checkout
- main @ 44bccff (code d27398b) · behind main 2 (as of the last fetch) · 19 changed tracked file(s)
- last fetch 10-12 00:53 UTC (0m ago) · HEAD last moved 10-12 00:44 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer d27398b · dashboard 7d3ab9f · lab-api d27398b · lab-sync d27398b · research d27398b · trader 3a98a65 · main's code d27398b

## Cron
- lab_ops: last 10-12 00:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 00:50 UTC (4m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-12 00:08 UTC (45m ago), exit 0, 79.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 00:53 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 32e87cb68ad8 · Lab 32e87cb68ad8 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 00:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 00:19:06 UTC (1×): `<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl`

```json vps-facts
{"at":"2026-10-12T00:54:03+00:00","checkout":{"behind":2,"branch":"main","changed":19,"code_commit":"d27398b","commit":"44bccff","head_moved":"2026-10-12T00:44:27+00:00","last_fetch":"2026-10-12T00:53:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d27398b","dashboard":"7d3ab9f","lab-api":"d27398b","lab-sync":"d27398b","research":"d27398b","trader":"3a98a65"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":19,"service":"analyzer","state":"running","uptime_s":485},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":106573},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":20559},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":168.8,"restarts":0,"service":"harvester","state":"running","uptime_s":56301},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":13,"service":"lab-api","state":"running","uptime_s":635},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":63.6,"restarts":19,"service":"lab-sync","state":"running","uptime_s":582},{"commit":null,"cpu_pct":5.14,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":409.3,"restarts":20,"service":"research","state":"running","uptime_s":609},{"commit":"3a98a6548f4c","cpu_pct":33.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.3,"restarts":0,"service":"trader","state":"running","uptime_s":2743}],"cron":{"lab_ops":{"at":"2026-10-12T00:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T00:50:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-12T00:08:21+00:00","exit":0,"seconds":79.5}},"disk":{"data_gb":3.66,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":20.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 00:19:06","line":"<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T00:53:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"32e87cb68ad8","bundle_pending":null,"lab_bundle":"32e87cb68ad8","last_ok":"2026-10-12T00:53:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
