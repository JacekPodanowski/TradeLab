# VPS · 2026-10-22 02:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19m · restarts 9 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 10h · restarts 0 · CPU 6.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 22 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 10h · restarts 0 · CPU 7.8% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 4h 11m · restarts 6 · CPU 4.6% · mem 415 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 21m · restarts 9 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 21m · restarts 10 · CPU 0.1% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 20m · restarts 10 · CPU 0.0% · mem 2045 MiB of 5632 MiB (36%)
- **trader** running (healthy) · up 1d 12h · restarts 0 · CPU 0.6% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ f42abd5 (code 1181716) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 02:34 UTC (0m ago) · HEAD last moved 10-22 02:29 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 02:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 02:35 UTC (0m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-22 02:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 02:34 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 5d18b913f33c · Lab 5d18b913f33c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 02:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T02:35:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"1181716","commit":"f42abd5","head_moved":"2026-10-22T02:29:23+00:00","last_fetch":"2026-10-22T02:34:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":9,"service":"analyzer","state":"running","uptime_s":1155},{"commit":null,"cpu_pct":6.79,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":295780},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.5,"restarts":22,"service":"dashboard","state":"running","uptime_s":1272},{"commit":null,"cpu_pct":7.75,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":295780},{"commit":null,"cpu_pct":4.58,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":414.7,"restarts":6,"service":"harvester","state":"running","uptime_s":15082},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":1284},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":1294},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2044.9,"restarts":10,"service":"research","state":"running","uptime_s":1243},{"commit":"a21d6984b525","cpu_pct":0.55,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":132564}],"cron":{"lab_ops":{"at":"2026-10-22T02:34:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T02:35:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-22T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T02:34:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5d18b913f33c","bundle_pending":null,"lab_bundle":"5d18b913f33c","last_ok":"2026-10-22T02:34:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
