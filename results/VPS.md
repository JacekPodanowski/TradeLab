# VPS · 2026-10-22 16:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 28m · restarts 4 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 0h · restarts 0 · CPU 2.9% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 32m · restarts 26 · CPU 0.3% · mem 103 MiB of 256 MiB (40%)
- **db** running (healthy) · up 4d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 40m · restarts 13 · CPU 7.8% · mem 393 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 2h 32m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 33m · restarts 4 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 2h 32m · restarts 4 · CPU 103.9% · mem 921 MiB of 6144 MiB (15%)
- **trader** running (healthy) · up 6h 22m · restarts 0 · CPU 3.0% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ cfef617 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 16:43 UTC (0m ago) · HEAD last moved 10-22 16:32 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 16:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 16:40 UTC (3m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-22 16:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 16:43 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 16:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T16:44:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"cfef617","head_moved":"2026-10-22T16:32:39+00:00","last_fetch":"2026-10-22T16:43:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":8891},{"commit":null,"cpu_pct":2.92,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":346720},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":103.1,"restarts":26,"service":"dashboard","state":"running","uptime_s":9157},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":346720},{"commit":null,"cpu_pct":7.84,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":392.8,"restarts":13,"service":"harvester","state":"running","uptime_s":2433},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":9156},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.8,"restarts":4,"service":"lab-sync","state":"running","uptime_s":9188},{"commit":null,"cpu_pct":103.88,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":921.2,"restarts":4,"service":"research","state":"running","uptime_s":9147},{"commit":"efc9857b8379","cpu_pct":3.0,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.2,"restarts":0,"service":"trader","state":"running","uptime_s":22935}],"cron":{"lab_ops":{"at":"2026-10-22T16:43:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T16:40:05+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-22T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T16:43:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T16:43:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
