# VPS · 2026-10-23 13:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 0m · restarts 4 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 23h 4m · restarts 26 · CPU 0.2% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 20h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 56m · restarts 21 · CPU 9.0% · mem 407 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 23h 4m · restarts 4 · CPU 0.2% · mem 56 MiB of 256 MiB (22%)
- **lab-sync** running · up 23h 5m · restarts 4 · CPU 0.0% · mem 132 MiB of 256 MiB (52%)
- **research** running · up 23h 4m · restarts 4 · CPU 0.0% · mem 600 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 3.3% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 28238c0 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 13:15 UTC (0m ago) · HEAD last moved 10-23 13:03 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 13:15 UTC (0m ago), exit 0, 0.7 s
- lab_watchdog: last 10-23 13:15 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-23 13:07 UTC (8m ago), exit 0, 4.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 13:15 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 13:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T13:16:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"28238c0","head_moved":"2026-10-23T13:03:05+00:00","last_fetch":"2026-10-23T13:15:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":82809},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":420638},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":83075},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.9,"restarts":0,"service":"db","state":"running","uptime_s":420638},{"commit":null,"cpu_pct":9.02,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":406.6,"restarts":21,"service":"harvester","state":"running","uptime_s":3366},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":56.3,"restarts":4,"service":"lab-api","state":"running","uptime_s":83074},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.1,"restarts":4,"service":"lab-sync","state":"running","uptime_s":83106},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":600.0,"restarts":4,"service":"research","state":"running","uptime_s":83065},{"commit":"efc9857b8379","cpu_pct":3.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.3,"restarts":0,"service":"trader","state":"running","uptime_s":96853}],"cron":{"lab_ops":{"at":"2026-10-23T13:15:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-10-23T13:15:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-23T13:07:05+00:00","exit":0,"seconds":4.5}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T13:15:34+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T13:15:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
