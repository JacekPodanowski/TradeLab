# VPS · 2026-10-22 08:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 41m · restarts 9 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 3d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 43m · restarts 22 · CPU 0.9% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 3d 16h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 53m · restarts 9 · CPU 3.0% · mem 398 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 6h 43m · restarts 9 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 6h 43m · restarts 10 · CPU 0.0% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 6h 42m · restarts 10 · CPU 0.0% · mem 450 MiB of 5632 MiB (8%)
- **trader** running (healthy) · up 1d 19h · restarts 0 · CPU 0.8% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.26 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ c39dacf (code 1181716) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 08:56 UTC (0m ago) · HEAD last moved 10-22 08:47 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 1181716 · dashboard 1181716 · lab-api 1181716 · lab-sync 1181716 · research 1181716 · trader a21d698 · main's code 1181716

## Cron
- lab_ops: last 10-22 08:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 08:55 UTC (1m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-22 08:07 UTC (49m ago), exit 0, 2.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 08:56 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 08:55 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T08:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"1181716","commit":"c39dacf","head_moved":"2026-10-22T08:47:43+00:00","last_fetch":"2026-10-22T08:56:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"1181716","dashboard":"1181716","lab-api":"1181716","lab-sync":"1181716","research":"1181716","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":24074},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":318699},{"commit":null,"cpu_pct":0.89,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.1,"restarts":22,"service":"dashboard","state":"running","uptime_s":24191},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":318699},{"commit":null,"cpu_pct":3.04,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":398.1,"restarts":9,"service":"harvester","state":"running","uptime_s":6832},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":24203},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.5,"restarts":10,"service":"lab-sync","state":"running","uptime_s":24213},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":449.9,"restarts":10,"service":"research","state":"running","uptime_s":24162},{"commit":"a21d6984b525","cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.5,"restarts":0,"service":"trader","state":"running","uptime_s":155483}],"cron":{"lab_ops":{"at":"2026-10-22T08:56:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T08:55:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-22T08:07:04+00:00","exit":0,"seconds":2.8}},"disk":{"data_gb":6.26,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T08:55:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T08:56:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
