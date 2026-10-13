# VPS · 2026-10-13 00:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 41m · restarts 26 · CPU 0.0% · mem 392 MiB of 768 MiB (51%)
- **autoheal** running (healthy) · up 2d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 5h · restarts 0 · CPU 0.0% · mem 20 MiB of 320 MiB (6%)
- **harvester** running · up 1h 17m · restarts 5 · CPU 59.6% · mem 613 MiB of 1024 MiB (60%)
- **lab-api** running (healthy) · up 10h 43m · restarts 20 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **lab-sync** running · up 10h 44m · restarts 26 · CPU 34.2% · mem 67 MiB of 256 MiB (26%)
- **research** running · up 10h 43m · restarts 27 · CPU 0.0% · mem 449 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 21h 4m · restarts 0 · CPU 1.6% · mem 30 MiB of 256 MiB (12%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 1b85b78 (code d2b3942) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-13 00:12 UTC (0m ago) · HEAD last moved 10-13 00:04 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-13 00:12 UTC (0m ago), exit 0, 1.1 s
- lab_watchdog: last 10-13 00:10 UTC (2m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-13 00:07 UTC (5m ago), exit 0, 4.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 00:13 UTC (-1m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 3f505eb6ae54 · Lab 3f505eb6ae54 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-13 00:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-13T00:13:01+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"d2b3942","commit":"1b85b78","head_moved":"2026-10-13T00:04:49+00:00","last_fetch":"2026-10-13T00:12:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":391.6,"restarts":26,"service":"analyzer","state":"running","uptime_s":38513},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":190511},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":19.6,"restarts":0,"service":"db","state":"running","uptime_s":104498},{"commit":null,"cpu_pct":59.57,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":612.7,"restarts":5,"service":"harvester","state":"running","uptime_s":4629},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.9,"restarts":20,"service":"lab-api","state":"running","uptime_s":38616},{"commit":null,"cpu_pct":34.25,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":67.4,"restarts":26,"service":"lab-sync","state":"running","uptime_s":38652},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":448.7,"restarts":27,"service":"research","state":"running","uptime_s":38597},{"commit":"1a80d4ccc6b8","cpu_pct":1.62,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":29.9,"restarts":0,"service":"trader","state":"running","uptime_s":75886}],"cron":{"lab_ops":{"at":"2026-10-13T00:12:02+00:00","exit":0,"seconds":1.1},"lab_watchdog":{"at":"2026-10-13T00:10:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-13T00:07:05+00:00","exit":0,"seconds":4.4}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T00:12:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3f505eb6ae54","bundle_pending":null,"lab_bundle":"3f505eb6ae54","last_ok":"2026-10-13T00:13:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
