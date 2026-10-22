# VPS · 2026-10-22 06:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 18m · restarts 9 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 20m · restarts 22 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 14h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 30m · restarts 8 · CPU 2.2% · mem 376 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 4h 20m · restarts 9 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 20m · restarts 10 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 4h 19m · restarts 10 · CPU 0.1% · mem 381 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 1d 16h · restarts 0 · CPU 0.4% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ b4b614a (code 1181716) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 06:33 UTC (0m ago) · HEAD last moved 10-22 06:25 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 06:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 06:30 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-22 06:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 06:33 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 5d18b913f33c · Lab 5d18b913f33c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 06:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T06:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"1181716","commit":"b4b614a","head_moved":"2026-10-22T06:25:34+00:00","last_fetch":"2026-10-22T06:33:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":15494},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":310119},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":22,"service":"dashboard","state":"running","uptime_s":15611},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":310119},{"commit":null,"cpu_pct":2.2,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":376.4,"restarts":8,"service":"harvester","state":"running","uptime_s":9058},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":15623},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.2,"restarts":10,"service":"lab-sync","state":"running","uptime_s":15633},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":380.7,"restarts":10,"service":"research","state":"running","uptime_s":15583},{"commit":"a21d6984b525","cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":146904}],"cron":{"lab_ops":{"at":"2026-10-22T06:33:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T06:30:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-22T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T06:33:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5d18b913f33c","bundle_pending":null,"lab_bundle":"5d18b913f33c","last_ok":"2026-10-22T06:33:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
