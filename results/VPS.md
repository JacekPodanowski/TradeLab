# VPS · 2026-10-23 07:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17h 8m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 17h 12m · restarts 26 · CPU 7.0% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 14h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 4m · restarts 19 · CPU 21.7% · mem 437 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 17h 12m · restarts 4 · CPU 2.5% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 17h 13m · restarts 4 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 17h 12m · restarts 4 · CPU 0.0% · mem 574 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 21h 2m · restarts 0 · CPU 35.0% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ 8bceaff (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 07:23 UTC (0m ago) · HEAD last moved 10-23 07:14 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 07:23 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-23 07:20 UTC (3m ago), exit 0, 3.5 s
- trader_autodeploy: last 10-23 07:07 UTC (17m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 07:23 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 07:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T07:24:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"8bceaff","head_moved":"2026-10-23T07:14:08+00:00","last_fetch":"2026-10-23T07:23:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":61689},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":399518},{"commit":null,"cpu_pct":7.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.4,"restarts":26,"service":"dashboard","state":"running","uptime_s":61955},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.6,"restarts":0,"service":"db","state":"running","uptime_s":399518},{"commit":null,"cpu_pct":21.72,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":437.4,"restarts":19,"service":"harvester","state":"running","uptime_s":256},{"commit":null,"cpu_pct":2.55,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":61954},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":61986},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":573.9,"restarts":4,"service":"research","state":"running","uptime_s":61946},{"commit":"efc9857b8379","cpu_pct":35.02,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.0,"restarts":0,"service":"trader","state":"running","uptime_s":75734}],"cron":{"lab_ops":{"at":"2026-10-23T07:23:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-23T07:20:06+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-10-23T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T07:23:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T07:23:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
