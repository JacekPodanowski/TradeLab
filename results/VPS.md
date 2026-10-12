# VPS · 2026-10-12 16:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 2m · restarts 26 · CPU 0.0% · mem 281 MiB of 768 MiB (37%)
- **autoheal** running (healthy) · up 1d 21h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 21h 22m · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 4h 53m · restarts 1 · CPU 13.7% · mem 490 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 3h 4m · restarts 20 · CPU 28.8% · mem 73 MiB of 256 MiB (29%)
- **lab-sync** running · up 3h 5m · restarts 26 · CPU 0.1% · mem 88 MiB of 256 MiB (34%)
- **research** running · up 3h 4m · restarts 27 · CPU 0.1% · mem 324 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 13h 25m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 7cef946 (code d2b3942) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-12 16:33 UTC (0m ago) · HEAD last moved 10-12 16:19 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 16:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 16:30 UTC (4m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-12 16:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 16:33 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 89a38b965c4d · Lab 89a38b965c4d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 16:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T16:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d2b3942","commit":"7cef946","head_moved":"2026-10-12T16:19:43+00:00","last_fetch":"2026-10-12T16:33:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":280.9,"restarts":26,"service":"analyzer","state":"running","uptime_s":10974},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":162973},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.6,"restarts":0,"service":"db","state":"running","uptime_s":76959},{"commit":null,"cpu_pct":13.67,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":489.8,"restarts":1,"service":"harvester","state":"running","uptime_s":17592},{"commit":null,"cpu_pct":28.81,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.3,"restarts":20,"service":"lab-api","state":"running","uptime_s":11078},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":88.2,"restarts":26,"service":"lab-sync","state":"running","uptime_s":11114},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":323.6,"restarts":27,"service":"research","state":"running","uptime_s":11059},{"commit":"1a80d4ccc6b8","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.4,"restarts":0,"service":"trader","state":"running","uptime_s":48348}],"cron":{"lab_ops":{"at":"2026-10-12T16:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T16:30:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-12T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T16:33:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"89a38b965c4d","bundle_pending":null,"lab_bundle":"89a38b965c4d","last_ok":"2026-10-12T16:33:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
