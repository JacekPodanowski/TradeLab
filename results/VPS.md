# VPS · 2026-10-23 00:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 32m · restarts 4 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 4d 8h · restarts 0 · CPU 3.3% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 10h 36m · restarts 26 · CPU 0.6% · mem 42 MiB of 256 MiB (17%)
- **db** running (healthy) · up 4d 8h · restarts 0 · CPU 0.0% · mem 27 MiB of 128 MiB (21%)
- **harvester** running · up 1h 14m · restarts 16 · CPU 9.2% · mem 424 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 10h 36m · restarts 4 · CPU 0.3% · mem 20 MiB of 256 MiB (8%)
- **lab-sync** running · up 10h 37m · restarts 4 · CPU 45.4% · mem 91 MiB of 256 MiB (35%)
- **research** running · up 10h 36m · restarts 4 · CPU 486.0% · mem 2608 MiB of 6144 MiB (42%)
- **trader** running (healthy) · up 14h 26m · restarts 0 · CPU 11.5% · mem 156 MiB of 512 MiB (30%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ 555700d (code ed836c7) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-23 00:47 UTC (0m ago) · HEAD last moved 10-23 00:42 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 00:47 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-23 00:45 UTC (3m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-23 00:07 UTC (40m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 00:48 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 37 task(s), about 0.0 h · status 10-23 00:48 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T00:48:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"ed836c7","commit":"555700d","head_moved":"2026-10-23T00:42:50+00:00","last_fetch":"2026-10-23T00:47:04+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.5,"restarts":4,"service":"analyzer","state":"running","uptime_s":37929},{"commit":null,"cpu_pct":3.33,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":375758},{"commit":null,"cpu_pct":0.55,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":42.5,"restarts":26,"service":"dashboard","state":"running","uptime_s":38195},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.8,"restarts":0,"service":"db","state":"running","uptime_s":375758},{"commit":null,"cpu_pct":9.15,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":424.4,"restarts":16,"service":"harvester","state":"running","uptime_s":4454},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":38194},{"commit":null,"cpu_pct":45.42,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.8,"restarts":4,"service":"lab-sync","state":"running","uptime_s":38226},{"commit":null,"cpu_pct":486.01,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":2608.1,"restarts":4,"service":"research","state":"running","uptime_s":38185},{"commit":"efc9857b8379","cpu_pct":11.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":155.5,"restarts":0,"service":"trader","state":"running","uptime_s":51973}],"cron":{"lab_ops":{"at":"2026-10-23T00:47:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-23T00:45:01+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-23T00:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":37,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T00:48:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T00:48:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
