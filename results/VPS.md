# VPS · 2026-10-23 05:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 14h 45m · restarts 4 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 14h 49m · restarts 26 · CPU 0.2% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 12h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 11m · restarts 18 · CPU 2.2% · mem 384 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 14h 49m · restarts 4 · CPU 0.5% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 14h 50m · restarts 4 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 14h 49m · restarts 4 · CPU 0.0% · mem 555 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 18h 39m · restarts 0 · CPU 3.1% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.2 of 95.8 GB used

## Checkout
- main @ eb83925 (code ed836c7) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-23 05:00 UTC (0m ago) · HEAD last moved 10-23 04:54 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 05:00 UTC (0m ago), exit 0, 0.5 s
- lab_watchdog: last 10-23 05:00 UTC (0m ago), exit 0, 3.7 s
- trader_autodeploy: last 10-23 04:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · OFFLINE (lab-sync saw it 10-23 04:59 UTC (1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 05:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T05:01:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"ed836c7","commit":"eb83925","head_moved":"2026-10-23T04:54:00+00:00","last_fetch":"2026-10-23T05:00:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":159.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":53109},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":390938},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.5,"restarts":26,"service":"dashboard","state":"running","uptime_s":53375},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.5,"restarts":0,"service":"db","state":"running","uptime_s":390938},{"commit":null,"cpu_pct":2.24,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":384.0,"restarts":18,"service":"harvester","state":"running","uptime_s":681},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":53374},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.9,"restarts":4,"service":"lab-sync","state":"running","uptime_s":53406},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":555.2,"restarts":4,"service":"research","state":"running","uptime_s":53366},{"commit":"efc9857b8379","cpu_pct":3.12,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":67154}],"cron":{"lab_ops":{"at":"2026-10-23T05:00:03+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-23T05:00:05+00:00","exit":0,"seconds":3.7},"trader_autodeploy":{"at":"2026-10-23T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T05:00:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T04:59:17+00:00","mode":"<hidden>","online":false,"orders":0,"positions":6,"role":"primary"}}
```
