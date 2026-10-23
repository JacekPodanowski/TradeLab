# VPS · 2026-10-23 01:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 38m · restarts 4 · CPU 0.0% · mem 15 MiB of 3008 MiB (0%)
- **autoheal** running (healthy) · up 4d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 11h 42m · restarts 26 · CPU 0.3% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 9h · restarts 0 · CPU 3.9% · mem 21 MiB of 128 MiB (17%)
- **harvester** running · up 2h 20m · restarts 16 · CPU 2.0% · mem 406 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 11h 42m · restarts 4 · CPU 0.5% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 11h 43m · restarts 4 · CPU 0.0% · mem 105 MiB of 256 MiB (41%)
- **research** running · up 11h 42m · restarts 4 · CPU 0.0% · mem 2828 MiB of 6144 MiB (46%)
- **trader** running (healthy) · up 15h 32m · restarts 0 · CPU 3.9% · mem 179 MiB of 512 MiB (35%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ 5c872c0 (code ed836c7) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-23 01:53 UTC (0m ago) · HEAD last moved 10-23 01:45 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 01:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 01:50 UTC (3m ago), exit 0, 2.8 s
- trader_autodeploy: last 10-23 01:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 01:53 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 01:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T01:54:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"ed836c7","commit":"5c872c0","head_moved":"2026-10-23T01:45:44+00:00","last_fetch":"2026-10-23T01:53:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":14.9,"restarts":4,"service":"analyzer","state":"running","uptime_s":41889},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":379718},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.6,"restarts":26,"service":"dashboard","state":"running","uptime_s":42156},{"commit":null,"cpu_pct":3.86,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":21.4,"restarts":0,"service":"db","state":"running","uptime_s":379718},{"commit":null,"cpu_pct":1.99,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":406.0,"restarts":16,"service":"harvester","state":"running","uptime_s":8414},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":42154},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.1,"restarts":4,"service":"lab-sync","state":"running","uptime_s":42186},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":2828.3,"restarts":4,"service":"research","state":"running","uptime_s":42146},{"commit":"efc9857b8379","cpu_pct":3.9,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":179.0,"restarts":0,"service":"trader","state":"running","uptime_s":55934}],"cron":{"lab_ops":{"at":"2026-10-23T01:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T01:50:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-10-23T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T01:53:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T01:53:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
