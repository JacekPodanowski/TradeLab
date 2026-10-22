# VPS · 2026-10-22 20:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 41m · restarts 4 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 4h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 45m · restarts 26 · CPU 0.2% · mem 101 MiB of 256 MiB (40%)
- **db** running (healthy) · up 4d 4h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 23m · restarts 14 · CPU 1.6% · mem 377 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 6h 45m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 6h 46m · restarts 4 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 6h 45m · restarts 4 · CPU 0.0% · mem 321 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 10h 35m · restarts 0 · CPU 3.2% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ c8981ea (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 20:56 UTC (0m ago) · HEAD last moved 10-22 20:46 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 20:56 UTC (0m ago), exit 0, 1.0 s
- lab_watchdog: last 10-22 20:55 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-22 20:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 20:56 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 20:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T20:57:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"c8981ea","head_moved":"2026-10-22T20:46:07+00:00","last_fetch":"2026-10-22T20:56:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.1,"restarts":4,"service":"analyzer","state":"running","uptime_s":24069},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":361898},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":101.4,"restarts":26,"service":"dashboard","state":"running","uptime_s":24336},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":361898},{"commit":null,"cpu_pct":1.56,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":377.4,"restarts":14,"service":"harvester","state":"running","uptime_s":8604},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":24334},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":24366},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":320.9,"restarts":4,"service":"research","state":"running","uptime_s":24326},{"commit":"efc9857b8379","cpu_pct":3.19,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.4,"restarts":0,"service":"trader","state":"running","uptime_s":38114}],"cron":{"lab_ops":{"at":"2026-10-22T20:56:02+00:00","exit":0,"seconds":1.0},"lab_watchdog":{"at":"2026-10-22T20:55:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-22T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T20:56:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T20:56:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
