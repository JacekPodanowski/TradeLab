# VPS · 2026-10-12 01:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 31m · restarts 20 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 6h 15m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 16h 11m · restarts 0 · CPU 71.8% · mem 578 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 31m · restarts 14 · CPU 0.5% · mem 77 MiB of 256 MiB (30%)
- **lab-sync** running · up 32m · restarts 20 · CPU 0.0% · mem 83 MiB of 256 MiB (32%)
- **research** running · up 31m · restarts 21 · CPU 140.3% · mem 445 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 18m · restarts 0 · CPU 3.6% · mem 62 MiB of 256 MiB (24%)

## Disk
- data/: 3.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 20.4 of 95.8 GB used

## Checkout
- main @ 8b9c166 (code 67a9076) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-12 01:27 UTC (0m ago) · HEAD last moved 10-12 01:27 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 67a9076 · dashboard 7d3ab9f · lab-api 67a9076 · lab-sync 67a9076 · research 67a9076 · trader 152d2c1 · main's code 67a9076

## Cron
- lab_ops: last 10-12 01:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 01:25 UTC (2m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-12 01:08 UTC (18m ago), exit 0, 85.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 01:26 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader cc2d1765e104 · Lab a1fa7b08ffe9 · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 01:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 00:19:06 UTC (1×): `<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl`

```json vps-facts
{"at":"2026-10-12T01:27:03+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"67a9076","commit":"8b9c166","head_moved":"2026-10-12T01:27:03+00:00","last_fetch":"2026-10-12T01:27:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"67a9076","dashboard":"7d3ab9f","lab-api":"67a9076","lab-sync":"67a9076","research":"67a9076","trader":"152d2c1"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":20,"service":"analyzer","state":"running","uptime_s":1861},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":108553},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":22540},{"commit":null,"cpu_pct":71.81,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":577.5,"restarts":0,"service":"harvester","state":"running","uptime_s":58281},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.0,"restarts":14,"service":"lab-api","state":"running","uptime_s":1892},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":82.8,"restarts":20,"service":"lab-sync","state":"running","uptime_s":1936},{"commit":null,"cpu_pct":140.32,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":445.0,"restarts":21,"service":"research","state":"running","uptime_s":1894},{"commit":"152d2c1b81c4","cpu_pct":3.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":0,"service":"trader","state":"running","uptime_s":1116}],"cron":{"lab_ops":{"at":"2026-10-12T01:26:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T01:25:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-12T01:08:28+00:00","exit":0,"seconds":85.8}},"disk":{"data_gb":3.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":20.4},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 00:19:06","line":"<hidden>.evidence.config.EvidenceError: decide.climb_better: unknown method 'climb_score' (known: any, bh, bootstrap_better, ci, climb_better, climb_check, climb_noise, drawdown, dsr, effect, flip, fl"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T01:26:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cc2d1765e104","bundle_pending":null,"lab_bundle":"a1fa7b08ffe9","last_ok":"2026-10-12T01:26:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
