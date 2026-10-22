# VPS · 2026-10-22 06:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 45m · restarts 9 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 47m · restarts 22 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 13h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 57m · restarts 8 · CPU 1.5% · mem 393 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 3h 47m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 47m · restarts 10 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 3h 46m · restarts 10 · CPU 101.5% · mem 866 MiB of 5632 MiB (15%)
- **trader** running (healthy) · up 1d 16h · restarts 0 · CPU 0.3% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ cdfd728 (code 1181716) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 06:00 UTC (0m ago) · HEAD last moved 10-22 05:54 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 06:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 06:00 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-22 05:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 06:00 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 5d18b913f33c · Lab 5d18b913f33c · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 06:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T06:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1181716","commit":"cdfd728","head_moved":"2026-10-22T05:54:03+00:00","last_fetch":"2026-10-22T06:00:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":13514},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":308139},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.3,"restarts":22,"service":"dashboard","state":"running","uptime_s":13631},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.3,"restarts":0,"service":"db","state":"running","uptime_s":308139},{"commit":null,"cpu_pct":1.47,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":392.8,"restarts":8,"service":"harvester","state":"running","uptime_s":7078},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":13643},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.6,"restarts":10,"service":"lab-sync","state":"running","uptime_s":13653},{"commit":null,"cpu_pct":101.45,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":865.5,"restarts":10,"service":"research","state":"running","uptime_s":13603},{"commit":"a21d6984b525","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.6,"restarts":0,"service":"trader","state":"running","uptime_s":144924}],"cron":{"lab_ops":{"at":"2026-10-22T06:00:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T06:00:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-22T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T06:00:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5d18b913f33c","bundle_pending":null,"lab_bundle":"5d18b913f33c","last_ok":"2026-10-22T06:00:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
