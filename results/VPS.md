# VPS · 2026-10-23 04:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 13h 50m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 13h 54m · restarts 26 · CPU 0.4% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (27%)
- **harvester** running · up 1h 46m · restarts 17 · CPU 8.1% · mem 460 MiB of 1024 MiB (45%)
- **lab-api** running (healthy) · up 13h 54m · restarts 4 · CPU 0.8% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 13h 55m · restarts 4 · CPU 0.0% · mem 124 MiB of 256 MiB (48%)
- **research** running · up 13h 54m · restarts 4 · CPU 0.1% · mem 555 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 17h 44m · restarts 0 · CPU 2.2% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ 800368f (code ed836c7) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-23 04:05 UTC (0m ago) · HEAD last moved 10-23 03:51 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 04:05 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-23 04:05 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-23 03:07 UTC (58m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 04:05 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 04:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T04:06:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"ed836c7","commit":"800368f","head_moved":"2026-10-23T03:51:44+00:00","last_fetch":"2026-10-23T04:05:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":160.5,"restarts":4,"service":"analyzer","state":"running","uptime_s":49809},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":387638},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":50075},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":34.2,"restarts":0,"service":"db","state":"running","uptime_s":387638},{"commit":null,"cpu_pct":8.09,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":460.2,"restarts":17,"service":"harvester","state":"running","uptime_s":6386},{"commit":null,"cpu_pct":0.8,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":50074},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.9,"restarts":4,"service":"lab-sync","state":"running","uptime_s":50106},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":555.3,"restarts":4,"service":"research","state":"running","uptime_s":50065},{"commit":"efc9857b8379","cpu_pct":2.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.8,"restarts":0,"service":"trader","state":"running","uptime_s":63853}],"cron":{"lab_ops":{"at":"2026-10-23T04:05:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-23T04:05:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-23T03:07:05+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T04:05:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T04:05:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
