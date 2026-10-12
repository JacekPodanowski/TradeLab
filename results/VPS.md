# VPS · 2026-10-12 00:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 17 · CPU 0.0% · mem 49 MiB of 768 MiB (6%)
- **autoheal** running (healthy) · up 1d 4h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (4%)
- **db** running (healthy) · up 5h 0m · restarts 0 · CPU 0.0% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 14h 56m · restarts 0 · CPU 73.0% · mem 609 MiB of 1024 MiB (59%)
- **lab-api** running (healthy) · up 9m · restarts 11 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 17 · CPU 0.0% · mem 67 MiB of 256 MiB (26%)
- **research** running · up 9m · restarts 17 · CPU 1.4% · mem 2605 MiB of 5632 MiB (46%)
- **trader** running (healthy) · up 3m · restarts 0 · CPU 1.5% · mem 61 MiB of 256 MiB (24%)

## Disk
- data/: 3.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 20.0 of 95.8 GB used

## Checkout
- main @ 3a98a65 (code 8faa5dd) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-12 00:11 UTC (0m ago) · HEAD last moved 10-12 00:01 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8faa5dd · dashboard 7d3ab9f · lab-api 8faa5dd · lab-sync 8faa5dd · research 8faa5dd · trader 3a98a65 · main's code 8faa5dd

## Cron
- lab_ops: last 10-12 00:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 00:10 UTC (2m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-12 00:08 UTC (3m ago), exit 0, 79.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 00:11 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader 3bf163884dd9 · Lab 3bf163884dd9 · the same

## Research
- ON (default: default on) · queue 48 task(s), about 0.0 h · status 10-12 00:12 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-11 19:23:54 UTC (2×): `KeyError: 'min_ratio'`

```json vps-facts
{"at":"2026-10-12T00:12:02+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"8faa5dd","commit":"3a98a65","head_moved":"2026-10-12T00:01:49+00:00","last_fetch":"2026-10-12T00:11:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8faa5dd","dashboard":"7d3ab9f","lab-api":"8faa5dd","lab-sync":"8faa5dd","research":"8faa5dd","trader":"3a98a65"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":49.1,"restarts":17,"service":"analyzer","state":"running","uptime_s":371},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":2.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":104052},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":22.5,"restarts":0,"service":"db","state":"running","uptime_s":18039},{"commit":null,"cpu_pct":73.04,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":609.0,"restarts":0,"service":"harvester","state":"running","uptime_s":53781},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":11,"service":"lab-api","state":"running","uptime_s":584},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":67.3,"restarts":17,"service":"lab-sync","state":"running","uptime_s":619},{"commit":null,"cpu_pct":1.44,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2605.1,"restarts":17,"service":"research","state":"running","uptime_s":558},{"commit":"3a98a6548f4c","cpu_pct":1.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.3,"restarts":0,"service":"trader","state":"running","uptime_s":222}],"cron":{"lab_ops":{"at":"2026-10-12T00:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T00:10:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-12T00:08:21+00:00","exit":0,"seconds":79.5}},"disk":{"data_gb":3.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":20.0},"errors":{"tradelab-research":{"count":2,"last":"2026-10-11 19:23:54","line":"KeyError: 'min_ratio'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":48,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T00:12:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3bf163884dd9","bundle_pending":null,"lab_bundle":"3bf163884dd9","last_ok":"2026-10-12T00:11:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
