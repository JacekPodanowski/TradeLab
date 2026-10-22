# VPS · 2026-10-22 19:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 51m · restarts 4 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 2h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 55m · restarts 26 · CPU 0.2% · mem 107 MiB of 256 MiB (42%)
- **db** running (healthy) · up 4d 2h · restarts 0 · CPU 16.7% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 33m · restarts 14 · CPU 5.8% · mem 398 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 4h 55m · restarts 4 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 56m · restarts 4 · CPU 0.1% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 4h 55m · restarts 4 · CPU 0.0% · mem 298 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 8h 45m · restarts 0 · CPU 8.3% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ c87e4a8 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 19:06 UTC (0m ago) · HEAD last moved 10-22 18:55 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 19:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 19:05 UTC (1m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-22 19:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 19:06 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 19:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T19:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"c87e4a8","head_moved":"2026-10-22T18:55:16+00:00","last_fetch":"2026-10-22T19:06:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":17470},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":355299},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":107.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":17736},{"commit":null,"cpu_pct":16.69,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":355299},{"commit":null,"cpu_pct":5.82,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":398.0,"restarts":14,"service":"harvester","state":"running","uptime_s":2005},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":17735},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.5,"restarts":4,"service":"lab-sync","state":"running","uptime_s":17767},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":298.0,"restarts":4,"service":"research","state":"running","uptime_s":17726},{"commit":"efc9857b8379","cpu_pct":8.35,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.5,"restarts":0,"service":"trader","state":"running","uptime_s":31514}],"cron":{"lab_ops":{"at":"2026-10-22T19:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T19:05:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-22T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T19:06:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T19:06:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
