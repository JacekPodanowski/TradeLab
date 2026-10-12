# VPS · 2026-10-12 13:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 38m · restarts 25 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 18h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 18h 13m · restarts 0 · CPU 1.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 1h 44m · restarts 1 · CPU 3.4% · mem 443 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 42m · restarts 19 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 25 · CPU 0.0% · mem 90 MiB of 256 MiB (35%)
- **research** running · up 43m · restarts 26 · CPU 0.0% · mem 259 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 10h 16m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 5.05 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.0 of 95.8 GB used

## Checkout
- main @ 7288f47 (code 24ad9d3) · behind main 1 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-12 13:24 UTC (0m ago) · HEAD last moved 10-12 13:13 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 24ad9d3 · dashboard 7d3ab9f · lab-api 24ad9d3 · lab-sync 24ad9d3 · research 24ad9d3 · trader 1a80d4c · main's code 24ad9d3

## Cron
- lab_ops: last 10-12 13:24 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 13:25 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-12 13:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 13:24 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader caa7e4a0c230 · Lab caa7e4a0c230 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 13:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T13:25:03+00:00","checkout":{"behind":1,"branch":"main","changed":13,"code_commit":"24ad9d3","commit":"7288f47","head_moved":"2026-10-12T13:13:10+00:00","last_fetch":"2026-10-12T13:24:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"24ad9d3","dashboard":"7d3ab9f","lab-api":"24ad9d3","lab-sync":"24ad9d3","research":"24ad9d3","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.7,"restarts":25,"service":"analyzer","state":"running","uptime_s":2338},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":151633},{"commit":null,"cpu_pct":1.04,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":24.7,"restarts":0,"service":"db","state":"running","uptime_s":65619},{"commit":null,"cpu_pct":3.36,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":442.8,"restarts":1,"service":"harvester","state":"running","uptime_s":6252},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":19,"service":"lab-api","state":"running","uptime_s":2563},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":89.9,"restarts":25,"service":"lab-sync","state":"running","uptime_s":2582},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":258.7,"restarts":26,"service":"research","state":"running","uptime_s":2580},{"commit":"1a80d4ccc6b8","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.3,"restarts":0,"service":"trader","state":"running","uptime_s":37008}],"cron":{"lab_ops":{"at":"2026-10-12T13:24:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T13:25:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-12T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.05,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.0},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T13:24:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"caa7e4a0c230","bundle_pending":null,"lab_bundle":"caa7e4a0c230","last_ok":"2026-10-12T13:24:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
