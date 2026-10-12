# VPS · 2026-10-12 22:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 32m · restarts 26 · CPU 0.0% · mem 346 MiB of 768 MiB (45%)
- **autoheal** running (healthy) · up 2d 2h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 2h · restarts 0 · CPU 4.7% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 1h 9m · restarts 4 · CPU 18.1% · mem 385 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 8h 34m · restarts 20 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 8h 35m · restarts 26 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 8h 34m · restarts 27 · CPU 105.4% · mem 351 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 18h 55m · restarts 0 · CPU 0.9% · mem 68 MiB of 256 MiB (26%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 263b380 (code d2b3942) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 22:03 UTC (0m ago) · HEAD last moved 10-12 22:00 UTC (3m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 22:03 UTC (0m ago), exit 0, 1.2 s
- lab_watchdog: last 10-12 22:00 UTC (3m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-12 21:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 22:03 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 89a38b965c4d · Lab 89a38b965c4d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 22:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T22:04:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"d2b3942","commit":"263b380","head_moved":"2026-10-12T22:00:27+00:00","last_fetch":"2026-10-12T22:03:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":345.6,"restarts":26,"service":"analyzer","state":"running","uptime_s":30773},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":182771},{"commit":null,"cpu_pct":4.73,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.4,"restarts":0,"service":"db","state":"running","uptime_s":96758},{"commit":null,"cpu_pct":18.12,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.0,"restarts":4,"service":"harvester","state":"running","uptime_s":4153},{"commit":null,"cpu_pct":0.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":20,"service":"lab-api","state":"running","uptime_s":30876},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.7,"restarts":26,"service":"lab-sync","state":"running","uptime_s":30912},{"commit":null,"cpu_pct":105.42,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":351.1,"restarts":27,"service":"research","state":"running","uptime_s":30857},{"commit":"1a80d4ccc6b8","cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":0,"service":"trader","state":"running","uptime_s":68146}],"cron":{"lab_ops":{"at":"2026-10-12T22:03:03+00:00","exit":0,"seconds":1.2},"lab_watchdog":{"at":"2026-10-12T22:00:02+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-12T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T22:03:27+00:00"},"trader":{"broker_connected":true,"bundle_applied":"89a38b965c4d","bundle_pending":null,"lab_bundle":"89a38b965c4d","last_ok":"2026-10-12T22:03:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
