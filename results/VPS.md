# VPS · 2026-10-11 19:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 11 · CPU 0.0% · mem 48 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 0h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 21m · restarts 0 · CPU 1.2% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 10h 17m · restarts 0 · CPU 0.0% · mem 11 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 9m · restarts 5 · CPU 0.2% · mem 83 MiB of 256 MiB (32%)
- **lab-sync** running · up 10m · restarts 11 · CPU 0.1% · mem 64 MiB of 256 MiB (25%)
- **research** running · up 9m · restarts 11 · CPU 0.3% · mem 897 MiB of 5632 MiB (16%)
- **trader** running (healthy) · up 1h 24m · restarts 0 · CPU 0.7% · mem 61 MiB of 256 MiB (24%)

## Disk
- data/: 3.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 19.2 of 95.8 GB used

## Checkout
- main @ 4ff4d4d (code cc2f2a4) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-11 19:32 UTC (0m ago) · HEAD last moved 10-11 19:30 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer cc2f2a4 · dashboard 7d3ab9f · lab-api cc2f2a4 · lab-sync cc2f2a4 · research cc2f2a4 · trader b62f120 · main's code cc2f2a4

## Cron
- lab_ops: last 10-11 19:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-11 19:30 UTC (2m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-11 19:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-11 19:32 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader af200bcd0e1d · Lab af200bcd0e1d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-11 19:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-11T19:33:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"cc2f2a4","commit":"4ff4d4d","head_moved":"2026-10-11T19:30:23+00:00","last_fetch":"2026-10-11T19:32:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cc2f2a4","dashboard":"7d3ab9f","lab-api":"cc2f2a4","lab-sync":"cc2f2a4","research":"cc2f2a4","trader":"b62f120"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":47.6,"restarts":11,"service":"analyzer","state":"running","uptime_s":431},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":87312},{"commit":null,"cpu_pct":1.18,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.2,"restarts":0,"service":"db","state":"running","uptime_s":1299},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.2,"restarts":0,"service":"harvester","state":"running","uptime_s":37041},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":83.0,"restarts":5,"service":"lab-api","state":"running","uptime_s":564},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":63.9,"restarts":11,"service":"lab-sync","state":"running","uptime_s":606},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":896.9,"restarts":11,"service":"research","state":"running","uptime_s":548},{"commit":"b62f12030ea2","cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.0,"restarts":0,"service":"trader","state":"running","uptime_s":5098}],"cron":{"lab_ops":{"at":"2026-10-11T19:32:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-11T19:30:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-11T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":3.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":19.2},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-11T19:32:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"af200bcd0e1d","bundle_pending":null,"lab_bundle":"af200bcd0e1d","last_ok":"2026-10-11T19:32:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
