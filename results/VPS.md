# VPS · 2026-10-16 11:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 0m · restarts 11 · CPU 0.0% · mem 46 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **db** running (healthy) · up 4d 16h · restarts 0 · CPU 5.4% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 12m · restarts 1 · CPU 5.0% · mem 381 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 4m · restarts 11 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5m · restarts 11 · CPU 0.0% · mem 77 MiB of 256 MiB (30%)
- **research** running · up 5m · restarts 11 · CPU 12.7% · mem 140 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 0.3% · mem 133 MiB of 256 MiB (52%)

## Disk
- data/: 5.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.9 of 95.8 GB used

## Checkout
- main @ d76b197 (code 2446f7e) · behind main 3 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-16 11:28 UTC (0m ago) · HEAD last moved 10-16 11:23 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2446f7e · dashboard 7d3ab9f · lab-api 2446f7e · lab-sync 2446f7e · research 2446f7e · trader a21d698 · main's code 2446f7e

## Cron
- lab_ops: last 10-16 11:27 UTC (1m ago), exit 0, 2.0 s
- lab_watchdog: last 10-16 11:25 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-16 11:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 11:27 UTC (0m ago)) · broker connected · 1 position(s), 0 order(s)
- bundle: Trader 15bcd1ff0e96 · Lab 15bcd1ff0e96 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 11:28 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T11:28:04+00:00","checkout":{"behind":3,"branch":"main","changed":3,"code_commit":"2446f7e","commit":"d76b197","head_moved":"2026-10-16T11:23:04+00:00","last_fetch":"2026-10-16T11:28:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2446f7e","dashboard":"7d3ab9f","lab-api":"2446f7e","lab-sync":"2446f7e","research":"2446f7e","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":46.5,"restarts":11,"service":"analyzer","state":"running","uptime_s":52},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":490214},{"commit":null,"cpu_pct":5.4,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":404200},{"commit":null,"cpu_pct":5.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":380.7,"restarts":1,"service":"harvester","state":"running","uptime_s":763},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":11,"service":"lab-api","state":"running","uptime_s":277},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":77.3,"restarts":11,"service":"lab-sync","state":"running","uptime_s":310},{"commit":null,"cpu_pct":12.72,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":140.0,"restarts":11,"service":"research","state":"running","uptime_s":302},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":132.9,"restarts":0,"service":"trader","state":"running","uptime_s":86995}],"cron":{"lab_ops":{"at":"2026-10-16T11:27:03+00:00","exit":0,"seconds":2.0},"lab_watchdog":{"at":"2026-10-16T11:25:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-16T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T11:28:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"15bcd1ff0e96","bundle_pending":null,"lab_bundle":"15bcd1ff0e96","last_ok":"2026-10-16T11:27:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":1,"role":"primary"}}
```
