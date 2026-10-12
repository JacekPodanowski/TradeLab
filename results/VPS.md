# VPS · 2026-10-12 14:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 13m · restarts 26 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 19h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 19h 33m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 3h 4m · restarts 1 · CPU 115.8% · mem 618 MiB of 1024 MiB (60%)
- **lab-api** running (healthy) · up 1h 15m · restarts 20 · CPU 0.9% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 16m · restarts 26 · CPU 0.0% · mem 86 MiB of 256 MiB (34%)
- **research** running · up 1h 15m · restarts 27 · CPU 0.5% · mem 218 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 11h 36m · restarts 0 · CPU 34.9% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 5.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.0 of 95.8 GB used

## Checkout
- main @ b1c59ae (code d2b3942) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-12 14:44 UTC (0m ago) · HEAD last moved 10-12 14:31 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 14:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 14:45 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-12 14:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 14:44 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 8e2b019d7dbf · Lab 8e2b019d7dbf · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 14:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T14:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"d2b3942","commit":"b1c59ae","head_moved":"2026-10-12T14:31:05+00:00","last_fetch":"2026-10-12T14:44:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":26,"service":"analyzer","state":"running","uptime_s":4433},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":156431},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.0,"restarts":0,"service":"db","state":"running","uptime_s":70418},{"commit":null,"cpu_pct":115.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":617.7,"restarts":1,"service":"harvester","state":"running","uptime_s":11050},{"commit":null,"cpu_pct":0.91,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":20,"service":"lab-api","state":"running","uptime_s":4537},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":86.2,"restarts":26,"service":"lab-sync","state":"running","uptime_s":4573},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":218.5,"restarts":27,"service":"research","state":"running","uptime_s":4518},{"commit":"1a80d4ccc6b8","cpu_pct":34.91,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.4,"restarts":0,"service":"trader","state":"running","uptime_s":41806}],"cron":{"lab_ops":{"at":"2026-10-12T14:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T14:45:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-12T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.0},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T14:45:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8e2b019d7dbf","bundle_pending":null,"lab_bundle":"8e2b019d7dbf","last_ok":"2026-10-12T14:44:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
