# VPS · 2026-10-13 01:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 53m · restarts 27 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 2d 5h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 6h · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 2h 19m · restarts 5 · CPU 0.0% · mem 133 MiB of 1024 MiB (13%)
- **lab-api** running (healthy) · up 54m · restarts 21 · CPU 17.0% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 54m · restarts 27 · CPU 0.0% · mem 79 MiB of 256 MiB (31%)
- **research** running · up 54m · restarts 28 · CPU 0.1% · mem 993 MiB of 5632 MiB (18%)
- **trader** running (healthy) · up 22h 6m · restarts 0 · CPU 0.3% · mem 72 MiB of 256 MiB (28%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.2 of 95.8 GB used

## Checkout
- main @ a4f5456 (code 7d22e14) · behind main 2 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 10-13 01:14 UTC (0m ago) · HEAD last moved 10-13 01:07 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 7d22e14 · dashboard 7d3ab9f · lab-api 7d22e14 · lab-sync 7d22e14 · research 7d22e14 · trader 1a80d4c · main's code 7d22e14

## Cron
- lab_ops: last 10-13 01:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-13 01:15 UTC (-1m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-13 01:07 UTC (7m ago), exit 0, 5.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 01:14 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader bf461f9eca1c · Lab bf461f9eca1c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 01:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-13T01:15:03+00:00","checkout":{"behind":2,"branch":"main","changed":14,"code_commit":"7d22e14","commit":"a4f5456","head_moved":"2026-10-13T01:07:17+00:00","last_fetch":"2026-10-13T01:14:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7d22e14","dashboard":"7d3ab9f","lab-api":"7d22e14","lab-sync":"7d22e14","research":"7d22e14","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.4,"restarts":27,"service":"analyzer","state":"running","uptime_s":3232},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":194233},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.0,"restarts":0,"service":"db","state":"running","uptime_s":108220},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":132.6,"restarts":5,"service":"harvester","state":"running","uptime_s":8351},{"commit":null,"cpu_pct":16.97,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":21,"service":"lab-api","state":"running","uptime_s":3245},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":78.6,"restarts":27,"service":"lab-sync","state":"running","uptime_s":3273},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":993.2,"restarts":28,"service":"research","state":"running","uptime_s":3254},{"commit":"1a80d4ccc6b8","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.8,"restarts":0,"service":"trader","state":"running","uptime_s":79608}],"cron":{"lab_ops":{"at":"2026-10-13T01:14:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-13T01:15:05+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-13T01:07:06+00:00","exit":0,"seconds":5.4}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.2},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T01:14:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bf461f9eca1c","bundle_pending":null,"lab_bundle":"bf461f9eca1c","last_ok":"2026-10-13T01:14:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
