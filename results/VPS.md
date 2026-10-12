# VPS · 2026-10-12 13:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 26 · CPU 0.0% · mem 47 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 18h · restarts 0 · CPU 7.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 18h 38m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 2h 9m · restarts 1 · CPU 82.5% · mem 470 MiB of 1024 MiB (46%)
- **lab-api** running (healthy) · up 20m · restarts 20 · CPU 1.5% · mem 63 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 26 · CPU 0.0% · mem 70 MiB of 256 MiB (27%)
- **research** running · up 20m · restarts 27 · CPU 1.3% · mem 129 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 10h 41m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 5.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.0 of 95.8 GB used

## Checkout
- main @ dc1e041 (code d2b3942) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-12 13:49 UTC (0m ago) · HEAD last moved 10-12 13:44 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer d2b3942 · dashboard 7d3ab9f · lab-api d2b3942 · lab-sync d2b3942 · research d2b3942 · trader 1a80d4c · main's code d2b3942

## Cron
- lab_ops: last 10-12 13:49 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-12 13:50 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-12 13:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 13:49 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 803a26a79570 · Lab 803a26a79570 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 13:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T13:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"d2b3942","commit":"dc1e041","head_moved":"2026-10-12T13:44:31+00:00","last_fetch":"2026-10-12T13:49:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d2b3942","dashboard":"7d3ab9f","lab-api":"d2b3942","lab-sync":"d2b3942","research":"d2b3942","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.3,"restarts":26,"service":"analyzer","state":"running","uptime_s":1134},{"commit":null,"cpu_pct":7.04,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":153133},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":67119},{"commit":null,"cpu_pct":82.51,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":470.3,"restarts":1,"service":"harvester","state":"running","uptime_s":7752},{"commit":null,"cpu_pct":1.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.2,"restarts":20,"service":"lab-api","state":"running","uptime_s":1238},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":69.6,"restarts":26,"service":"lab-sync","state":"running","uptime_s":1274},{"commit":null,"cpu_pct":1.29,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":129.1,"restarts":27,"service":"research","state":"running","uptime_s":1219},{"commit":"1a80d4ccc6b8","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.3,"restarts":0,"service":"trader","state":"running","uptime_s":38507}],"cron":{"lab_ops":{"at":"2026-10-12T13:49:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-12T13:50:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-12T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.0},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T13:49:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"803a26a79570","bundle_pending":null,"lab_bundle":"803a26a79570","last_ok":"2026-10-12T13:49:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
