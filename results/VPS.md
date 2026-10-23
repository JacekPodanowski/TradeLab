# VPS · 2026-10-23 07:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17h 19m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 17h 23m · restarts 26 · CPU 0.2% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 15h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 15m · restarts 19 · CPU 3.6% · mem 410 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 17h 23m · restarts 4 · CPU 0.2% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 17h 24m · restarts 4 · CPU 0.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 17h 23m · restarts 4 · CPU 0.0% · mem 572 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 21h 13m · restarts 0 · CPU 30.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ b45b879 (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 07:34 UTC (0m ago) · HEAD last moved 10-23 07:29 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 07:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 07:35 UTC (-1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-23 07:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 07:34 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 07:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T07:35:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"b45b879","head_moved":"2026-10-23T07:29:59+00:00","last_fetch":"2026-10-23T07:34:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":62349},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":400178},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.4,"restarts":26,"service":"dashboard","state":"running","uptime_s":62616},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.8,"restarts":0,"service":"db","state":"running","uptime_s":400178},{"commit":null,"cpu_pct":3.63,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":410.3,"restarts":19,"service":"harvester","state":"running","uptime_s":917},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":62615},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":62647},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":571.9,"restarts":4,"service":"research","state":"running","uptime_s":62606},{"commit":"efc9857b8379","cpu_pct":30.3,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.1,"restarts":0,"service":"trader","state":"running","uptime_s":76394}],"cron":{"lab_ops":{"at":"2026-10-23T07:34:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T07:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-23T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T07:34:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T07:34:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
