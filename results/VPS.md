# VPS · 2026-10-13 00:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 30m · restarts 26 · CPU 0.0% · mem 396 MiB of 768 MiB (52%)
- **autoheal** running (healthy) · up 2d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 1d 4h · restarts 0 · CPU 0.0% · mem 18 MiB of 320 MiB (6%)
- **harvester** running · up 1h 6m · restarts 5 · CPU 150.0% · mem 578 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 10h 32m · restarts 20 · CPU 2.3% · mem 20 MiB of 256 MiB (8%)
- **lab-sync** running · up 10h 33m · restarts 26 · CPU 0.0% · mem 55 MiB of 256 MiB (22%)
- **research** running · up 10h 32m · restarts 27 · CPU 171.0% · mem 5500 MiB of 5632 MiB (98%)
- **trader** running (healthy) · up 20h 53m · restarts 0 · CPU 2.5% · mem 25 MiB of 256 MiB (10%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ 1ca765b (code d2b3942) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-13 00:01 UTC (0m ago) · HEAD last moved 10-12 23:49 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-13 00:01 UTC (0m ago), exit 0, 3.3 s
- lab_watchdog: last 10-13 00:00 UTC (1m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-12 23:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-13 00:01 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader 7ea0e66b2666 · Lab 7ea0e66b2666 · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 10-13 00:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-13T00:02:01+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"d2b3942","commit":"1ca765b","head_moved":"2026-10-12T23:49:16+00:00","last_fetch":"2026-10-13T00:01:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":396.1,"restarts":26,"service":"analyzer","state":"running","uptime_s":37852},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":189851},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":18.0,"restarts":0,"service":"db","state":"running","uptime_s":103837},{"commit":null,"cpu_pct":149.97,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":577.5,"restarts":5,"service":"harvester","state":"running","uptime_s":3968},{"commit":null,"cpu_pct":2.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.3,"restarts":20,"service":"lab-api","state":"running","uptime_s":37956},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":55.4,"restarts":26,"service":"lab-sync","state":"running","uptime_s":37992},{"commit":null,"cpu_pct":170.97,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":5499.9,"restarts":27,"service":"research","state":"running","uptime_s":37937},{"commit":"1a80d4ccc6b8","cpu_pct":2.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":24.7,"restarts":0,"service":"trader","state":"running","uptime_s":75226}],"cron":{"lab_ops":{"at":"2026-10-13T00:01:06+00:00","exit":0,"seconds":3.3},"lab_watchdog":{"at":"2026-10-13T00:00:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-12T23:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-13T00:01:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"7ea0e66b2666","bundle_pending":null,"lab_bundle":"7ea0e66b2666","last_ok":"2026-10-13T00:01:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
