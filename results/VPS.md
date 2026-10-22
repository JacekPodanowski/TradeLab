# VPS · 2026-10-22 16:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 55m · restarts 4 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 3d 23h · restarts 0 · CPU 4.4% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 59m · restarts 26 · CPU 0.2% · mem 103 MiB of 256 MiB (40%)
- **db** running (healthy) · up 3d 23h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 7m · restarts 13 · CPU 3.4% · mem 418 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 1h 59m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 0m · restarts 4 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 1h 59m · restarts 4 · CPU 0.0% · mem 248 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 5h 49m · restarts 0 · CPU 3.0% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 66ec1d5 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 16:10 UTC (0m ago) · HEAD last moved 10-22 16:01 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 16:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 16:10 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-22 16:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 16:10 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 16:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T16:11:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"66ec1d5","head_moved":"2026-10-22T16:01:15+00:00","last_fetch":"2026-10-22T16:10:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.7,"restarts":4,"service":"analyzer","state":"running","uptime_s":6910},{"commit":null,"cpu_pct":4.38,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":344739},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":103.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":7176},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":344739},{"commit":null,"cpu_pct":3.39,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":418.2,"restarts":13,"service":"harvester","state":"running","uptime_s":452},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":7175},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.0,"restarts":4,"service":"lab-sync","state":"running","uptime_s":7207},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":248.4,"restarts":4,"service":"research","state":"running","uptime_s":7167},{"commit":"efc9857b8379","cpu_pct":3.03,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.3,"restarts":0,"service":"trader","state":"running","uptime_s":20955}],"cron":{"lab_ops":{"at":"2026-10-22T16:10:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T16:10:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-22T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T16:10:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T16:10:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
