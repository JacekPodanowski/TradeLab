# VPS · 2026-10-23 12:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22h 27m · restarts 4 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 22h 31m · restarts 26 · CPU 0.2% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 20h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 23m · restarts 21 · CPU 7.5% · mem 425 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 22h 31m · restarts 4 · CPU 0.4% · mem 56 MiB of 256 MiB (22%)
- **lab-sync** running · up 22h 32m · restarts 4 · CPU 0.0% · mem 135 MiB of 256 MiB (53%)
- **research** running · up 22h 31m · restarts 4 · CPU 0.0% · mem 584 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 5.7% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 9737394 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 12:42 UTC (0m ago) · HEAD last moved 10-23 12:31 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 12:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 12:40 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-23 12:07 UTC (35m ago), exit 0, 0.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 12:42 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 12:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T12:43:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"9737394","head_moved":"2026-10-23T12:31:06+00:00","last_fetch":"2026-10-23T12:42:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":80829},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":418658},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":81095},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.9,"restarts":0,"service":"db","state":"running","uptime_s":418658},{"commit":null,"cpu_pct":7.54,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":424.6,"restarts":21,"service":"harvester","state":"running","uptime_s":1386},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":56.3,"restarts":4,"service":"lab-api","state":"running","uptime_s":81094},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":135.0,"restarts":4,"service":"lab-sync","state":"running","uptime_s":81126},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":584.5,"restarts":4,"service":"research","state":"running","uptime_s":81086},{"commit":"efc9857b8379","cpu_pct":5.7,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.1,"restarts":0,"service":"trader","state":"running","uptime_s":94874}],"cron":{"lab_ops":{"at":"2026-10-23T12:42:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T12:40:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-23T12:07:02+00:00","exit":0,"seconds":0.2}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T12:42:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T12:42:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
