# VPS · 2026-10-23 06:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16h 35m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 14h · restarts 0 · CPU 3.8% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 16h 39m · restarts 26 · CPU 0.5% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 14h · restarts 0 · CPU 8.4% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 2h 1m · restarts 18 · CPU 3.5% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 16h 39m · restarts 4 · CPU 0.4% · mem 17 MiB of 256 MiB (7%)
- **lab-sync** running · up 16h 40m · restarts 4 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 16h 39m · restarts 4 · CPU 0.0% · mem 566 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 20h 29m · restarts 0 · CPU 8.3% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ 4ad0c70 (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 06:50 UTC (0m ago) · HEAD last moved 10-23 06:43 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 06:50 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 06:50 UTC (0m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-23 06:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 06:50 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 06:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T06:51:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"4ad0c70","head_moved":"2026-10-23T06:43:23+00:00","last_fetch":"2026-10-23T06:50:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":59709},{"commit":null,"cpu_pct":3.78,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":397538},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.4,"restarts":26,"service":"dashboard","state":"running","uptime_s":59975},{"commit":null,"cpu_pct":8.4,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.6,"restarts":0,"service":"db","state":"running","uptime_s":397538},{"commit":null,"cpu_pct":3.52,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.8,"restarts":18,"service":"harvester","state":"running","uptime_s":7281},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.4,"restarts":4,"service":"lab-api","state":"running","uptime_s":59974},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":60006},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":566.2,"restarts":4,"service":"research","state":"running","uptime_s":59965},{"commit":"efc9857b8379","cpu_pct":8.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":73753}],"cron":{"lab_ops":{"at":"2026-10-23T06:50:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T06:50:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-23T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T06:50:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T06:50:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
