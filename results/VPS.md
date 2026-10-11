# VPS · 2026-10-11 21:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 26m · restarts 13 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 2h · restarts 0 · CPU 4.5% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 2h 10m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 12h 6m · restarts 0 · CPU 86.7% · mem 555 MiB of 1024 MiB (54%)
- **lab-api** running (healthy) · up 1h 27m · restarts 7 · CPU 0.6% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 27m · restarts 13 · CPU 0.0% · mem 79 MiB of 256 MiB (31%)
- **research** running · up 1h 26m · restarts 13 · CPU 0.1% · mem 217 MiB of 5632 MiB (4%)
- **trader** running (healthy) · up 3h 13m · restarts 0 · CPU 3.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 3.51 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.7 of 95.8 GB used

## Checkout
- main @ d76fd00 (code 7367f5f) · behind main 0 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-11 21:21 UTC (0m ago) · HEAD last moved 10-11 21:11 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7367f5f · dashboard 7d3ab9f · lab-api 7367f5f · lab-sync 7367f5f · research 7367f5f · trader b62f120 · main's code 7367f5f

## Cron
- lab_ops: last 10-11 21:21 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 21:20 UTC (1m ago), exit 0, 3.2 s
- trader_autodeploy: last 10-11 21:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 21:21 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 9ed20a780ed8 · Lab 9ed20a780ed8 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 21:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T21:22:03+00:00","checkout":{"behind":0,"branch":"main","changed":9,"code_commit":"7367f5f","commit":"d76fd00","head_moved":"2026-10-11T21:11:26+00:00","last_fetch":"2026-10-11T21:21:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7367f5f","dashboard":"7d3ab9f","lab-api":"7367f5f","lab-sync":"7367f5f","research":"7367f5f","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":13,"service":"analyzer","state":"running","uptime_s":5180},{"commit":null,"cpu_pct":4.53,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":93853},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.4,"restarts":0,"service":"db","state":"running","uptime_s":7840},{"commit":null,"cpu_pct":86.68,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":555.2,"restarts":0,"service":"harvester","state":"running","uptime_s":43581},{"commit":null,"cpu_pct":0.59,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":5236},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":78.7,"restarts":13,"service":"lab-sync","state":"running","uptime_s":5266},{"commit":null,"cpu_pct":0.13,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":216.8,"restarts":13,"service":"research","state":"running","uptime_s":5218},{"commit":"b62f12030ea2","cpu_pct":3.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.3,"restarts":0,"service":"trader","state":"running","uptime_s":11639}],"cron":{"lab_ops":{"at":"2026-10-11T21:21:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T21:20:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-10-11T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.51,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.7},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T21:21:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9ed20a780ed8","bundle_pending":null,"lab_bundle":"9ed20a780ed8","last_ok":"2026-10-11T21:21:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
