# VPS · 2026-10-18 00:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 2m · restarts 0 · CPU 0.0% · mem 146 MiB of 1536 MiB (9%)
- **autoheal** running (healthy) · up 7d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 4h 1m · restarts 0 · CPU 0.4% · mem 119 MiB of 256 MiB (46%)
- **db** running (healthy) · up 4h 7m · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (22%)
- **harvester** running · up 11m · restarts 3 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 4h 2m · restarts 0 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 2m · restarts 0 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 4h 2m · restarts 0 · CPU 105.4% · mem 2334 MiB of 4608 MiB (51%)
- **trader** running (healthy) · up 4h 2m · restarts 0 · CPU 8.4% · mem 142 MiB of 256 MiB (56%)

## Disk
- data/: 6.08 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.9 of 95.8 GB used

## Checkout
- main @ 844915b (code 8abf675) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-18 00:54 UTC (0m ago) · HEAD last moved 10-18 00:48 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 8abf675 · dashboard 8abf675 · lab-api 8abf675 · lab-sync 8abf675 · research 8abf675 · trader a21d698 · main's code 8abf675

## Cron
- lab_ops: last 10-18 00:54 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 00:55 UTC (0m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-18 00:07 UTC (47m ago), exit 0, 3.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 00:54 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 437938f10fd1 · Lab 437938f10fd1 · the same

## Research
- ON (default: default on) · queue 355 task(s), about 0.3 h · status 10-18 00:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-18T00:55:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8abf675","commit":"844915b","head_moved":"2026-10-18T00:48:15+00:00","last_fetch":"2026-10-18T00:54:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8abf675","dashboard":"8abf675","lab-api":"8abf675","lab-sync":"8abf675","research":"8abf675","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":145.6,"restarts":0,"service":"analyzer","state":"running","uptime_s":14535},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":625031},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":118.9,"restarts":0,"service":"dashboard","state":"running","uptime_s":14508},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.6,"restarts":0,"service":"db","state":"running","uptime_s":14825},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":3,"service":"harvester","state":"running","uptime_s":669},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":14535},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":14535},{"commit":null,"cpu_pct":105.37,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2333.7,"restarts":0,"service":"research","state":"running","uptime_s":14535},{"commit":"a21d6984b525","cpu_pct":8.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":142.5,"restarts":0,"service":"trader","state":"running","uptime_s":14535}],"cron":{"lab_ops":{"at":"2026-10-18T00:54:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T00:55:01+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-18T00:07:05+00:00","exit":0,"seconds":3.4}},"disk":{"data_gb":6.08,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.3,"queue_tasks":355,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T00:54:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"437938f10fd1","bundle_pending":null,"lab_bundle":"437938f10fd1","last_ok":"2026-10-18T00:54:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
