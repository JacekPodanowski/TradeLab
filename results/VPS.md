# VPS · 2026-10-22 02:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 41m · restarts 9 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 43m · restarts 22 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 10h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 4h 33m · restarts 6 · CPU 4.4% · mem 414 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 43m · restarts 9 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 43m · restarts 10 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 42m · restarts 10 · CPU 0.0% · mem 2065 MiB of 5632 MiB (37%)
- **trader** running (healthy) · up 1d 13h · restarts 0 · CPU 0.4% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.8 of 95.8 GB used

## Checkout
- main @ 0764c12 (code 1181716) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 02:56 UTC (0m ago) · HEAD last moved 10-22 02:45 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 02:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 02:55 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-22 02:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 02:56 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 5d18b913f33c · Lab 5d18b913f33c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 02:55 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T02:57:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1181716","commit":"0764c12","head_moved":"2026-10-22T02:45:05+00:00","last_fetch":"2026-10-22T02:56:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":9,"service":"analyzer","state":"running","uptime_s":2474},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":297099},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.5,"restarts":22,"service":"dashboard","state":"running","uptime_s":2591},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":297099},{"commit":null,"cpu_pct":4.38,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":414.2,"restarts":6,"service":"harvester","state":"running","uptime_s":16401},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":2603},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.1,"restarts":10,"service":"lab-sync","state":"running","uptime_s":2613},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":2065.4,"restarts":10,"service":"research","state":"running","uptime_s":2563},{"commit":"a21d6984b525","cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":133884}],"cron":{"lab_ops":{"at":"2026-10-22T02:56:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T02:55:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-22T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T02:55:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5d18b913f33c","bundle_pending":null,"lab_bundle":"5d18b913f33c","last_ok":"2026-10-22T02:56:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
