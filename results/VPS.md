# VPS · 2026-10-12 18:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 14m · restarts 26 · CPU 0.0% · mem 267 MiB of 768 MiB (35%)
- **autoheal** running (healthy) · up 1d 23h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 23h 34m · restarts 0 · CPU 0.0% · mem 26 MiB of 320 MiB (8%)
- **harvester** running · up 1h 53m · restarts 2 · CPU 5.5% · mem 378 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 5h 16m · restarts 20 · CPU 1.0% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 17m · restarts 26 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 5h 16m · restarts 27 · CPU 0.0% · mem 328 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 15h 37m · restarts 0 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)

## Disk
- data/: 5.1 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.1 of 95.8 GB used

## Checkout
- main @ c2201f1 (code d2b3942) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 18:45 UTC (0m ago) · HEAD last moved 10-12 18:39 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 18:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 18:45 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-12 18:07 UTC (38m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 18:45 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 89a38b965c4d · Lab 89a38b965c4d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 18:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T18:46:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"d2b3942","commit":"c2201f1","head_moved":"2026-10-12T18:39:04+00:00","last_fetch":"2026-10-12T18:45:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":267.1,"restarts":26,"service":"analyzer","state":"running","uptime_s":18894},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":170892},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.5,"restarts":0,"service":"db","state":"running","uptime_s":84879},{"commit":null,"cpu_pct":5.49,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":378.2,"restarts":2,"service":"harvester","state":"running","uptime_s":6802},{"commit":null,"cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.2,"restarts":20,"service":"lab-api","state":"running","uptime_s":18997},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.6,"restarts":26,"service":"lab-sync","state":"running","uptime_s":19033},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":328.0,"restarts":27,"service":"research","state":"running","uptime_s":18978},{"commit":"1a80d4ccc6b8","cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.1,"restarts":0,"service":"trader","state":"running","uptime_s":56267}],"cron":{"lab_ops":{"at":"2026-10-12T18:45:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T18:45:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-12T18:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":5.1,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.1},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T18:45:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"89a38b965c4d","bundle_pending":null,"lab_bundle":"89a38b965c4d","last_ok":"2026-10-12T18:45:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
