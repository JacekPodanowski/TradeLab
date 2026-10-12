# VPS · 2026-10-12 12:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 32m · restarts 24 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 17h 26m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 57m · restarts 1 · CPU 31.1% · mem 478 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 31m · restarts 18 · CPU 0.6% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 32m · restarts 24 · CPU 0.5% · mem 87 MiB of 256 MiB (34%)
- **research** running · up 31m · restarts 25 · CPU 0.0% · mem 165 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 9h 29m · restarts 0 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)

## Disk
- data/: 5.05 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ edf3c9c (code bf82f5c) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 12:37 UTC (0m ago) · HEAD last moved 10-12 12:36 UTC (1m ago)
- lock files: none

## Code each service runs
- analyzer bf82f5c · dashboard 7d3ab9f · lab-api bf82f5c · lab-sync bf82f5c · research bf82f5c · trader 1a80d4c · main's code bf82f5c

## Cron
- lab_ops: last 10-12 12:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 12:35 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-12 12:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 12:37 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader f784c050eb83 · Lab f784c050eb83 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 12:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T12:38:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"bf82f5c","commit":"edf3c9c","head_moved":"2026-10-12T12:36:49+00:00","last_fetch":"2026-10-12T12:37:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"bf82f5c","dashboard":"7d3ab9f","lab-api":"bf82f5c","lab-sync":"bf82f5c","research":"bf82f5c","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":24,"service":"analyzer","state":"running","uptime_s":1923},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":148813},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":62800},{"commit":null,"cpu_pct":31.06,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":477.7,"restarts":1,"service":"harvester","state":"running","uptime_s":3432},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.6,"restarts":18,"service":"lab-api","state":"running","uptime_s":1908},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":87.3,"restarts":24,"service":"lab-sync","state":"running","uptime_s":1934},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":164.8,"restarts":25,"service":"research","state":"running","uptime_s":1876},{"commit":"1a80d4ccc6b8","cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":0,"service":"trader","state":"running","uptime_s":34188}],"cron":{"lab_ops":{"at":"2026-10-12T12:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T12:35:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-12T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.05,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T12:37:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f784c050eb83","bundle_pending":null,"lab_bundle":"f784c050eb83","last_ok":"2026-10-12T12:37:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
