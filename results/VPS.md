# VPS · 2026-10-12 15:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 46m · restarts 26 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 19h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (1%)
- **db** running (healthy) · up 20h 5m · restarts 0 · CPU 6.4% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 3h 36m · restarts 1 · CPU 7.0% · mem 504 MiB of 1024 MiB (49%)
- **lab-api** running (healthy) · up 1h 47m · restarts 20 · CPU 0.5% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 48m · restarts 26 · CPU 0.1% · mem 74 MiB of 256 MiB (29%)
- **research** running · up 1h 47m · restarts 27 · CPU 0.0% · mem 167 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 12h 8m · restarts 0 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)

## Disk
- data/: 5.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.0 of 95.8 GB used

## Checkout
- main @ 4d48ce8 (code d2b3942) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-12 15:16 UTC (0m ago) · HEAD last moved 10-12 15:02 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 15:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 15:15 UTC (2m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-12 15:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 15:16 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 77e701ab3a1a · Lab 77e701ab3a1a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 15:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T15:17:08+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"d2b3942","commit":"4d48ce8","head_moved":"2026-10-12T15:02:05+00:00","last_fetch":"2026-10-12T15:16:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":26,"service":"analyzer","state":"running","uptime_s":6360},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":158358},{"commit":null,"cpu_pct":6.44,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.0,"restarts":0,"service":"db","state":"running","uptime_s":72345},{"commit":null,"cpu_pct":7.05,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":504.5,"restarts":1,"service":"harvester","state":"running","uptime_s":12977},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":20,"service":"lab-api","state":"running","uptime_s":6463},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":73.6,"restarts":26,"service":"lab-sync","state":"running","uptime_s":6499},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":166.6,"restarts":27,"service":"research","state":"running","uptime_s":6444},{"commit":"1a80d4ccc6b8","cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.4,"restarts":0,"service":"trader","state":"running","uptime_s":43733}],"cron":{"lab_ops":{"at":"2026-10-12T15:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T15:15:03+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-12T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.0},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T15:16:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"77e701ab3a1a","bundle_pending":null,"lab_bundle":"77e701ab3a1a","last_ok":"2026-10-12T15:16:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
