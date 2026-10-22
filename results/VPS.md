# VPS · 2026-10-22 08:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 8m · restarts 9 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 3d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 10m · restarts 22 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 3d 15h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 20m · restarts 9 · CPU 2.1% · mem 400 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 6h 10m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 6h 10m · restarts 10 · CPU 0.1% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 6h 9m · restarts 10 · CPU 10.9% · mem 447 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 1d 18h · restarts 0 · CPU 0.4% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ d2a09fb (code 1181716) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 08:23 UTC (0m ago) · HEAD last moved 10-22 08:16 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 08:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 08:20 UTC (3m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-22 08:07 UTC (16m ago), exit 0, 2.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 08:23 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 08:24 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T08:24:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"1181716","commit":"d2a09fb","head_moved":"2026-10-22T08:16:16+00:00","last_fetch":"2026-10-22T08:23:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":22094},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":316719},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.1,"restarts":22,"service":"dashboard","state":"running","uptime_s":22211},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":316719},{"commit":null,"cpu_pct":2.1,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":399.7,"restarts":9,"service":"harvester","state":"running","uptime_s":4852},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":22223},{"commit":null,"cpu_pct":0.1,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.3,"restarts":10,"service":"lab-sync","state":"running","uptime_s":22233},{"commit":null,"cpu_pct":10.89,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":446.6,"restarts":10,"service":"research","state":"running","uptime_s":22182},{"commit":"a21d6984b525","cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.7,"restarts":0,"service":"trader","state":"running","uptime_s":153503}],"cron":{"lab_ops":{"at":"2026-10-22T08:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T08:20:04+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-22T08:07:04+00:00","exit":0,"seconds":2.8}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T08:24:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T08:23:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
