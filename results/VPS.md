# VPS · 2026-10-23 05:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 15h 29m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 15h 33m · restarts 26 · CPU 1.1% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 4d 13h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 55m · restarts 18 · CPU 9.8% · mem 377 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 15h 33m · restarts 4 · CPU 3.4% · mem 20 MiB of 256 MiB (8%)
- **lab-sync** running · up 15h 34m · restarts 4 · CPU 0.0% · mem 121 MiB of 256 MiB (47%)
- **research** running · up 15h 33m · restarts 4 · CPU 104.6% · mem 758 MiB of 6144 MiB (12%)
- **trader** running (healthy) · up 19h 23m · restarts 0 · CPU 87.4% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ 3109230 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 05:44 UTC (0m ago) · HEAD last moved 10-23 05:40 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 05:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 05:45 UTC (-1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-23 05:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 05:44 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 05:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T05:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"3109230","head_moved":"2026-10-23T05:40:20+00:00","last_fetch":"2026-10-23T05:44:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":55750},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":393579},{"commit":null,"cpu_pct":1.11,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":26,"service":"dashboard","state":"running","uptime_s":56016},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.6,"restarts":0,"service":"db","state":"running","uptime_s":393579},{"commit":null,"cpu_pct":9.75,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":376.7,"restarts":18,"service":"harvester","state":"running","uptime_s":3322},{"commit":null,"cpu_pct":3.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":56015},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.1,"restarts":4,"service":"lab-sync","state":"running","uptime_s":56047},{"commit":null,"cpu_pct":104.61,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":757.9,"restarts":4,"service":"research","state":"running","uptime_s":56006},{"commit":"efc9857b8379","cpu_pct":87.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.5,"restarts":0,"service":"trader","state":"running","uptime_s":69794}],"cron":{"lab_ops":{"at":"2026-10-23T05:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T05:45:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-23T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T05:44:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T05:44:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
