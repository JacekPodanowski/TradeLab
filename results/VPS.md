# VPS · 2026-10-12 12:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21m · restarts 24 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 17h 15m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 46m · restarts 1 · CPU 0.0% · mem 42 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 20m · restarts 18 · CPU 0.2% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 24 · CPU 0.0% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 20m · restarts 25 · CPU 0.1% · mem 252 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 9h 18m · restarts 0 · CPU 0.6% · mem 67 MiB of 256 MiB (26%)

## Disk
- data/: 5.05 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.9 of 95.8 GB used

## Checkout
- main @ c72547b (code bf82f5c) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-12 12:26 UTC (0m ago) · HEAD last moved 10-12 12:21 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer bf82f5c · dashboard 7d3ab9f · lab-api bf82f5c · lab-sync bf82f5c · research bf82f5c · trader 1a80d4c · main's code bf82f5c

## Cron
- lab_ops: last 10-12 12:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 12:25 UTC (1m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-12 12:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 12:26 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader f784c050eb83 · Lab f784c050eb83 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 12:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T12:27:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"bf82f5c","commit":"c72547b","head_moved":"2026-10-12T12:21:23+00:00","last_fetch":"2026-10-12T12:26:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"bf82f5c","dashboard":"7d3ab9f","lab-api":"bf82f5c","lab-sync":"bf82f5c","research":"bf82f5c","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":24,"service":"analyzer","state":"running","uptime_s":1261},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":148151},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":62138},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":41.6,"restarts":1,"service":"harvester","state":"running","uptime_s":2770},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.6,"restarts":18,"service":"lab-api","state":"running","uptime_s":1246},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":85.1,"restarts":24,"service":"lab-sync","state":"running","uptime_s":1272},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":251.6,"restarts":25,"service":"research","state":"running","uptime_s":1214},{"commit":"1a80d4ccc6b8","cpu_pct":0.62,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":0,"service":"trader","state":"running","uptime_s":33526}],"cron":{"lab_ops":{"at":"2026-10-12T12:26:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T12:25:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-12T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.05,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.9},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T12:26:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f784c050eb83","bundle_pending":null,"lab_bundle":"f784c050eb83","last_ok":"2026-10-12T12:26:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
