# VPS · 2026-10-23 06:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 15h 51m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 15h 55m · restarts 26 · CPU 0.2% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 4d 13h · restarts 0 · CPU 2.2% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 1h 17m · restarts 18 · CPU 1.4% · mem 377 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 15h 55m · restarts 4 · CPU 0.8% · mem 20 MiB of 256 MiB (8%)
- **lab-sync** running · up 15h 56m · restarts 4 · CPU 0.1% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 15h 55m · restarts 4 · CPU 0.0% · mem 561 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 19h 45m · restarts 0 · CPU 4.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ 1e255d9 (code ed836c7) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-23 06:06 UTC (0m ago) · HEAD last moved 10-23 05:55 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 06:06 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-23 06:05 UTC (1m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-23 06:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 06:06 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 06:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T06:07:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"ed836c7","commit":"1e255d9","head_moved":"2026-10-23T05:55:59+00:00","last_fetch":"2026-10-23T06:06:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":57068},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":394898},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":26,"service":"dashboard","state":"running","uptime_s":57335},{"commit":null,"cpu_pct":2.16,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":394898},{"commit":null,"cpu_pct":1.42,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":376.9,"restarts":18,"service":"harvester","state":"running","uptime_s":4641},{"commit":null,"cpu_pct":0.83,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":57334},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.2,"restarts":4,"service":"lab-sync","state":"running","uptime_s":57366},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":560.6,"restarts":4,"service":"research","state":"running","uptime_s":57325},{"commit":"efc9857b8379","cpu_pct":4.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.9,"restarts":0,"service":"trader","state":"running","uptime_s":71113}],"cron":{"lab_ops":{"at":"2026-10-23T06:06:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-23T06:05:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-23T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T06:06:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T06:06:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
