# VPS · 2026-10-23 00:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 48m · restarts 4 · CPU 0.0% · mem 161 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 52m · restarts 26 · CPU 0.3% · mem 101 MiB of 256 MiB (40%)
- **db** running (healthy) · up 4d 7h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 30m · restarts 16 · CPU 2.2% · mem 431 MiB of 1024 MiB (42%)
- **lab-api** running (healthy) · up 9h 52m · restarts 4 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 9h 53m · restarts 4 · CPU 0.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 9h 52m · restarts 4 · CPU 0.0% · mem 340 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 13h 42m · restarts 0 · CPU 4.2% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 338338b (code ed836c7) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-23 00:03 UTC (0m ago) · HEAD last moved 10-22 23:55 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 00:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 00:00 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-22 23:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 00:03 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 00:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T00:04:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"ed836c7","commit":"338338b","head_moved":"2026-10-22T23:55:22+00:00","last_fetch":"2026-10-23T00:03:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":160.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":35289},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":373119},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":101.4,"restarts":26,"service":"dashboard","state":"running","uptime_s":35556},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.3,"restarts":0,"service":"db","state":"running","uptime_s":373119},{"commit":null,"cpu_pct":2.2,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":430.6,"restarts":16,"service":"harvester","state":"running","uptime_s":1815},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":35555},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.7,"restarts":4,"service":"lab-sync","state":"running","uptime_s":35587},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":340.5,"restarts":4,"service":"research","state":"running","uptime_s":35546},{"commit":"efc9857b8379","cpu_pct":4.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.3,"restarts":0,"service":"trader","state":"running","uptime_s":49334}],"cron":{"lab_ops":{"at":"2026-10-23T00:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T00:00:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-22T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T00:03:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-23T00:03:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
