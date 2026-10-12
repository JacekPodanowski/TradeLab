# VPS · 2026-10-12 01:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 20 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5h 53m · restarts 0 · CPU 0.0% · mem 24 MiB of 320 MiB (8%)
- **harvester** running · up 15h 49m · restarts 0 · CPU 0.0% · mem 169 MiB of 1024 MiB (16%)
- **lab-api** running (healthy) · up 9m · restarts 14 · CPU 1.2% · mem 72 MiB of 256 MiB (28%)
- **lab-sync** running · up 10m · restarts 20 · CPU 0.0% · mem 63 MiB of 256 MiB (25%)
- **research** running · up 9m · restarts 21 · CPU 6.2% · mem 355 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 56m · restarts 0 · CPU 42.2% · mem 80 MiB of 256 MiB (31%)

## Disk
- data/: 3.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 20.2 of 95.8 GB used

## Checkout
- main @ 152d2c1 (code 67a9076) · behind main 0 (as of the last fetch) · 15 changed tracked file(s)
- last fetch 10-12 01:04 UTC (0m ago) · HEAD last moved 10-12 00:57 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 67a9076 · dashboard 7d3ab9f · lab-api 67a9076 · lab-sync 67a9076 · research 67a9076 · trader 3a98a65 · main's code 67a9076

## Cron
- lab_ops: last 10-12 01:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 01:05 UTC (0m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-12 00:08 UTC (56m ago), exit 0, 79.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 01:04 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 9e225342a3f0 · Lab 9e225342a3f0 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 01:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 00:19:06 UTC (1×): `<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl`

```json vps-facts
{"at":"2026-10-12T01:05:03+00:00","checkout":{"behind":0,"branch":"main","changed":15,"code_commit":"67a9076","commit":"152d2c1","head_moved":"2026-10-12T00:57:58+00:00","last_fetch":"2026-10-12T01:04:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"67a9076","dashboard":"7d3ab9f","lab-api":"67a9076","lab-sync":"67a9076","research":"67a9076","trader":"3a98a65"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":20,"service":"analyzer","state":"running","uptime_s":540},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":107233},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.5,"restarts":0,"service":"db","state":"running","uptime_s":21219},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":168.8,"restarts":0,"service":"harvester","state":"running","uptime_s":56961},{"commit":null,"cpu_pct":1.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.1,"restarts":14,"service":"lab-api","state":"running","uptime_s":572},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":63.3,"restarts":20,"service":"lab-sync","state":"running","uptime_s":616},{"commit":null,"cpu_pct":6.19,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":354.6,"restarts":21,"service":"research","state":"running","uptime_s":574},{"commit":"3a98a6548f4c","cpu_pct":42.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":79.7,"restarts":0,"service":"trader","state":"running","uptime_s":3403}],"cron":{"lab_ops":{"at":"2026-10-12T01:04:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T01:05:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-12T00:08:21+00:00","exit":0,"seconds":79.5}},"disk":{"data_gb":3.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":20.2},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 00:19:06","line":"<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T01:04:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e225342a3f0","bundle_pending":null,"lab_bundle":"9e225342a3f0","last_ok":"2026-10-12T01:04:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
