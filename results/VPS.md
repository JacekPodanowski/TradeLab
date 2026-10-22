# VPS · 2026-10-22 05:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 34m · restarts 9 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 36m · restarts 22 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 13h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 46m · restarts 8 · CPU 2.5% · mem 393 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 36m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 36m · restarts 10 · CPU 0.3% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 3h 35m · restarts 10 · CPU 0.0% · mem 379 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 1d 16h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ 74c50f5 (code 1181716) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 05:49 UTC (0m ago) · HEAD last moved 10-22 05:38 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 05:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 05:50 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-22 05:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 05:49 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 5d18b913f33c · Lab 5d18b913f33c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 05:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T05:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1181716","commit":"74c50f5","head_moved":"2026-10-22T05:38:23+00:00","last_fetch":"2026-10-22T05:49:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":12855},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":307480},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.3,"restarts":22,"service":"dashboard","state":"running","uptime_s":12972},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.3,"restarts":0,"service":"db","state":"running","uptime_s":307480},{"commit":null,"cpu_pct":2.46,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":392.6,"restarts":8,"service":"harvester","state":"running","uptime_s":6419},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":12984},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.4,"restarts":10,"service":"lab-sync","state":"running","uptime_s":12994},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":379.2,"restarts":10,"service":"research","state":"running","uptime_s":12943},{"commit":"a21d6984b525","cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":144264}],"cron":{"lab_ops":{"at":"2026-10-22T05:49:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T05:50:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-22T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T05:49:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5d18b913f33c","bundle_pending":null,"lab_bundle":"5d18b913f33c","last_ok":"2026-10-22T05:49:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
