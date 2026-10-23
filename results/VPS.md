# VPS · 2026-10-23 14:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 55m · restarts 4 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 21h · restarts 0 · CPU 16.4% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 23h 59m · restarts 26 · CPU 0.2% · mem 22 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 21h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 1h 51m · restarts 21 · CPU 6.6% · mem 417 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 23h 59m · restarts 4 · CPU 0.6% · mem 57 MiB of 256 MiB (22%)
- **lab-sync** running · up 1d 0h · restarts 4 · CPU 0.0% · mem 132 MiB of 256 MiB (52%)
- **research** running · up 23h 59m · restarts 4 · CPU 0.0% · mem 600 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 5.5% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 679e9b2 (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 14:11 UTC (-1m ago) · HEAD last moved 10-23 14:06 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 14:10 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-23 14:10 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-23 14:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 14:11 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 14:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T14:11:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"679e9b2","head_moved":"2026-10-23T14:06:51+00:00","last_fetch":"2026-10-23T14:11:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":86110},{"commit":null,"cpu_pct":16.4,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":423939},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":21.5,"restarts":26,"service":"dashboard","state":"running","uptime_s":86376},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.8,"restarts":0,"service":"db","state":"running","uptime_s":423939},{"commit":null,"cpu_pct":6.64,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":417.2,"restarts":21,"service":"harvester","state":"running","uptime_s":6667},{"commit":null,"cpu_pct":0.63,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":57.0,"restarts":4,"service":"lab-api","state":"running","uptime_s":86375},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.1,"restarts":4,"service":"lab-sync","state":"running","uptime_s":86407},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":599.7,"restarts":4,"service":"research","state":"running","uptime_s":86366},{"commit":"efc9857b8379","cpu_pct":5.49,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.7,"restarts":0,"service":"trader","state":"running","uptime_s":100154}],"cron":{"lab_ops":{"at":"2026-10-23T14:10:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-23T14:10:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-23T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T14:10:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T14:11:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
