# VPS · 2026-10-23 14:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 44m · restarts 4 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 21h · restarts 0 · CPU 40.8% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 23h 48m · restarts 26 · CPU 84.0% · mem 22 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 21h · restarts 0 · CPU 0.9% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 1h 40m · restarts 21 · CPU 42.8% · mem 417 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 23h 48m · restarts 4 · CPU 72.6% · mem 70 MiB of 256 MiB (27%)
- **lab-sync** running · up 23h 49m · restarts 4 · CPU 0.0% · mem 132 MiB of 256 MiB (51%)
- **research** running · up 23h 48m · restarts 4 · CPU 0.0% · mem 600 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 115.6% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 9924eec (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 13:59 UTC (0m ago) · HEAD last moved 10-23 13:50 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 13:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 14:00 UTC (-1m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-23 13:07 UTC (52m ago), exit 0, 4.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 13:59 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 13:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T14:00:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"9924eec","head_moved":"2026-10-23T13:50:58+00:00","last_fetch":"2026-10-23T13:59:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":85450},{"commit":null,"cpu_pct":40.76,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":423279},{"commit":null,"cpu_pct":83.97,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":21.5,"restarts":26,"service":"dashboard","state":"running","uptime_s":85717},{"commit":null,"cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.8,"restarts":0,"service":"db","state":"running","uptime_s":423279},{"commit":null,"cpu_pct":42.76,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":417.0,"restarts":21,"service":"harvester","state":"running","uptime_s":6007},{"commit":null,"cpu_pct":72.61,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.0,"restarts":4,"service":"lab-api","state":"running","uptime_s":85715},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":131.8,"restarts":4,"service":"lab-sync","state":"running","uptime_s":85747},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":599.7,"restarts":4,"service":"research","state":"running","uptime_s":85707},{"commit":"efc9857b8379","cpu_pct":115.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.7,"restarts":0,"service":"trader","state":"running","uptime_s":99495}],"cron":{"lab_ops":{"at":"2026-10-23T13:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T14:00:04+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-23T13:07:05+00:00","exit":0,"seconds":4.5}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T13:59:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T13:59:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
