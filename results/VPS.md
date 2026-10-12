# VPS · 2026-10-12 23:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 8m · restarts 26 · CPU 0.0% · mem 372 MiB of 768 MiB (48%)
- **autoheal** running (healthy) · up 2d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 4h · restarts 0 · CPU 5.8% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 44m · restarts 5 · CPU 11.6% · mem 384 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10h 10m · restarts 20 · CPU 0.9% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10h 11m · restarts 26 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 10h 10m · restarts 27 · CPU 0.0% · mem 351 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 20h 31m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 017d3aa (code d2b3942) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-12 23:39 UTC (0m ago) · HEAD last moved 10-12 23:33 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 23:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 23:40 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-12 23:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 23:39 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 7ea0e66b2666 · Lab 7ea0e66b2666 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 23:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T23:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d2b3942","commit":"017d3aa","head_moved":"2026-10-12T23:33:48+00:00","last_fetch":"2026-10-12T23:39:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":372.2,"restarts":26,"service":"analyzer","state":"running","uptime_s":36535},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":188533},{"commit":null,"cpu_pct":5.79,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.7,"restarts":0,"service":"db","state":"running","uptime_s":102520},{"commit":null,"cpu_pct":11.59,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":384.4,"restarts":5,"service":"harvester","state":"running","uptime_s":2651},{"commit":null,"cpu_pct":0.9,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":20,"service":"lab-api","state":"running","uptime_s":36638},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.2,"restarts":26,"service":"lab-sync","state":"running","uptime_s":36674},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":351.1,"restarts":27,"service":"research","state":"running","uptime_s":36619},{"commit":"1a80d4ccc6b8","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.8,"restarts":0,"service":"trader","state":"running","uptime_s":73908}],"cron":{"lab_ops":{"at":"2026-10-12T23:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T23:40:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-12T23:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T23:39:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"7ea0e66b2666","bundle_pending":null,"lab_bundle":"7ea0e66b2666","last_ok":"2026-10-12T23:39:58+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
