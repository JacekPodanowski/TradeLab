# VPS · 2026-10-22 09:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 14m · restarts 9 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 16m · restarts 22 · CPU 0.5% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 26m · restarts 10 · CPU 4.0% · mem 442 MiB of 1024 MiB (43%)
- **lab-api** running (healthy) · up 7h 16m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 7h 16m · restarts 10 · CPU 81.4% · mem 116 MiB of 256 MiB (46%)
- **research** running · up 7h 15m · restarts 10 · CPU 0.6% · mem 459 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 1d 19h · restarts 0 · CPU 37.6% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ cc0918d (code 1181716) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 09:29 UTC (1m ago) · HEAD last moved 10-22 09:18 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 09:29 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-22 09:30 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-22 09:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 09:30 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 09:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T09:30:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"1181716","commit":"cc0918d","head_moved":"2026-10-22T09:18:31+00:00","last_fetch":"2026-10-22T09:29:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":26054},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":320679},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.2,"restarts":22,"service":"dashboard","state":"running","uptime_s":26171},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.4,"restarts":0,"service":"db","state":"running","uptime_s":320679},{"commit":null,"cpu_pct":4.01,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":441.6,"restarts":10,"service":"harvester","state":"running","uptime_s":1607},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":26183},{"commit":null,"cpu_pct":81.37,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.5,"restarts":10,"service":"lab-sync","state":"running","uptime_s":26193},{"commit":null,"cpu_pct":0.6,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":459.2,"restarts":10,"service":"research","state":"running","uptime_s":26142},{"commit":"a21d6984b525","cpu_pct":37.64,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":157463}],"cron":{"lab_ops":{"at":"2026-10-22T09:29:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-22T09:30:02+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-22T09:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T09:29:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T09:30:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
