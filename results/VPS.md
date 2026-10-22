# VPS · 2026-10-22 17:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 1m · restarts 4 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 0h · restarts 0 · CPU 9.6% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 3h 5m · restarts 26 · CPU 36.9% · mem 103 MiB of 256 MiB (40%)
- **db** running (healthy) · up 4d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 13m · restarts 13 · CPU 2.4% · mem 419 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 3h 5m · restarts 4 · CPU 41.6% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 6m · restarts 4 · CPU 0.2% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 3h 5m · restarts 4 · CPU 61.7% · mem 255 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 6h 55m · restarts 0 · CPU 30.2% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ d97ca9b (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 17:16 UTC (0m ago) · HEAD last moved 10-22 17:04 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 17:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 17:15 UTC (2m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-22 17:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 17:16 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 17:15 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T17:17:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"d97ca9b","head_moved":"2026-10-22T17:04:07+00:00","last_fetch":"2026-10-22T17:16:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":10873},{"commit":null,"cpu_pct":9.58,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":348702},{"commit":null,"cpu_pct":36.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":103.0,"restarts":26,"service":"dashboard","state":"running","uptime_s":11140},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":348702},{"commit":null,"cpu_pct":2.42,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":419.2,"restarts":13,"service":"harvester","state":"running","uptime_s":4416},{"commit":null,"cpu_pct":41.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":4,"service":"lab-api","state":"running","uptime_s":11138},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.0,"restarts":4,"service":"lab-sync","state":"running","uptime_s":11171},{"commit":null,"cpu_pct":61.7,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":255.3,"restarts":4,"service":"research","state":"running","uptime_s":11130},{"commit":"efc9857b8379","cpu_pct":30.21,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.2,"restarts":0,"service":"trader","state":"running","uptime_s":24918}],"cron":{"lab_ops":{"at":"2026-10-22T17:16:03+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T17:15:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-22T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T17:15:15+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T17:16:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
