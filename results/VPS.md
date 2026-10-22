# VPS · 2026-10-22 10:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 48m · restarts 9 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 50m · restarts 22 · CPU 52.3% · mem 140 MiB of 256 MiB (55%)
- **db** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 0m · restarts 10 · CPU 29.9% · mem 436 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 7h 50m · restarts 9 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 7h 50m · restarts 10 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 7h 49m · restarts 10 · CPU 0.2% · mem 458 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 0.7% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ c2a18a2 (code 1181716) · behind main 1 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-22 10:03 UTC (0m ago) · HEAD last moved 10-22 09:54 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 10:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 10:00 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-22 09:57 UTC (6m ago), exit 0, 2.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 10:03 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 10:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T10:04:02+00:00","checkout":{"behind":1,"branch":"main","changed":3,"code_commit":"1181716","commit":"c2a18a2","head_moved":"2026-10-22T09:54:14+00:00","last_fetch":"2026-10-22T10:03:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":28093},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":322718},{"commit":null,"cpu_pct":52.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":139.7,"restarts":22,"service":"dashboard","state":"running","uptime_s":28210},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.4,"restarts":0,"service":"db","state":"running","uptime_s":322718},{"commit":null,"cpu_pct":29.92,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":435.6,"restarts":10,"service":"harvester","state":"running","uptime_s":3647},{"commit":null,"cpu_pct":0.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":28222},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.7,"restarts":10,"service":"lab-sync","state":"running","uptime_s":28232},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":458.3,"restarts":10,"service":"research","state":"running","uptime_s":28182},{"commit":"a21d6984b525","cpu_pct":0.73,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.7,"restarts":0,"service":"trader","state":"running","uptime_s":159503}],"cron":{"lab_ops":{"at":"2026-10-22T10:03:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T10:00:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-22T09:57:09+00:00","exit":0,"seconds":2.5}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T10:03:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T10:03:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
