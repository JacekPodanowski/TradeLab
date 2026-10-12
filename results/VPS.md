# VPS · 2026-10-12 19:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 20m · restarts 26 · CPU 0.0% · mem 368 MiB of 768 MiB (48%)
- **autoheal** running (healthy) · up 2d 0h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 0h · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 58m · restarts 3 · CPU 4.2% · mem 375 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 6h 22m · restarts 20 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 6h 23m · restarts 26 · CPU 0.0% · mem 92 MiB of 256 MiB (36%)
- **research** running · up 6h 22m · restarts 27 · CPU 0.0% · mem 340 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 16h 43m · restarts 0 · CPU 0.7% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 2f4f262 (code d2b3942) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-12 19:51 UTC (0m ago) · HEAD last moved 10-12 19:40 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 19:51 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 19:50 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-12 19:07 UTC (45m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 19:51 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 89a38b965c4d · Lab 89a38b965c4d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 19:51 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T19:52:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"d2b3942","commit":"2f4f262","head_moved":"2026-10-12T19:40:57+00:00","last_fetch":"2026-10-12T19:51:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":368.5,"restarts":26,"service":"analyzer","state":"running","uptime_s":22854},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":174852},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.5,"restarts":0,"service":"db","state":"running","uptime_s":88839},{"commit":null,"cpu_pct":4.23,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":375.3,"restarts":3,"service":"harvester","state":"running","uptime_s":3498},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":20,"service":"lab-api","state":"running","uptime_s":22957},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":91.8,"restarts":26,"service":"lab-sync","state":"running","uptime_s":22993},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":340.4,"restarts":27,"service":"research","state":"running","uptime_s":22938},{"commit":"1a80d4ccc6b8","cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.4,"restarts":0,"service":"trader","state":"running","uptime_s":60227}],"cron":{"lab_ops":{"at":"2026-10-12T19:51:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T19:50:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-12T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T19:51:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"89a38b965c4d","bundle_pending":null,"lab_bundle":"89a38b965c4d","last_ok":"2026-10-12T19:51:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
