# VPS · 2026-10-15 13:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 5 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 17h · restarts 0 · CPU 7.6% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 18h · restarts 0 · CPU 3.3% · mem 31 MiB of 320 MiB (10%)
- **harvester** running · up 50m · restarts 1 · CPU 2.1% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10m · restarts 5 · CPU 0.2% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 5 · CPU 0.0% · mem 75 MiB of 256 MiB (29%)
- **research** running · up 9m · restarts 5 · CPU 319.4% · mem 1140 MiB of 5632 MiB (20%)
- **trader** running (healthy) · up 1h 56m · restarts 0 · CPU 2.4% · mem 92 MiB of 256 MiB (36%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 1408224 (code dc78aa9) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-15 13:14 UTC (0m ago) · HEAD last moved 10-15 13:04 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer dc78aa9 · dashboard 7d3ab9f · lab-api dc78aa9 · lab-sync dc78aa9 · research dc78aa9 · trader a21d698 · main's code dc78aa9

## Cron
- lab_ops: last 10-15 13:14 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 13:15 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-15 13:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 13:14 UTC (0m ago)) · broker not connected · 5 position(s), 0 order(s)
- bundle: Trader c17138517666 · Lab c17138517666 · the same

## Research
- ON (default: default on) · queue 721 task(s), about 0.5 h · status 10-15 13:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T13:15:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"dc78aa9","commit":"1408224","head_moved":"2026-10-15T13:04:17+00:00","last_fetch":"2026-10-15T13:14:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"dc78aa9","dashboard":"7d3ab9f","lab-api":"dc78aa9","lab-sync":"dc78aa9","research":"dc78aa9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":5,"service":"analyzer","state":"running","uptime_s":502},{"commit":null,"cpu_pct":7.61,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":410232},{"commit":null,"cpu_pct":3.29,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.8,"restarts":0,"service":"db","state":"running","uptime_s":324219},{"commit":null,"cpu_pct":2.14,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.6,"restarts":1,"service":"harvester","state":"running","uptime_s":3013},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":5,"service":"lab-api","state":"running","uptime_s":626},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":74.8,"restarts":5,"service":"lab-sync","state":"running","uptime_s":653},{"commit":null,"cpu_pct":319.41,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1139.7,"restarts":5,"service":"research","state":"running","uptime_s":591},{"commit":"a21d6984b525","cpu_pct":2.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":92.5,"restarts":0,"service":"trader","state":"running","uptime_s":7013}],"cron":{"lab_ops":{"at":"2026-10-15T13:14:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T13:15:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-15T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.5,"queue_tasks":721,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T13:15:00+00:00"},"trader":{"broker_connected":false,"bundle_applied":"c17138517666","bundle_pending":null,"lab_bundle":"c17138517666","last_ok":"2026-10-15T13:14:44+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
