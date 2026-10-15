# VPS · 2026-10-15 11:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10m · restarts 1 · CPU 0.0% · mem 410 MiB of 1536 MiB (27%)
- **autoheal** running (healthy) · up 4d 16h · restarts 0 · CPU 12.8% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 16h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (10%)
- **harvester** running · up 13h 26m · restarts 0 · CPU 4.3% · mem 573 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 9m · restarts 1 · CPU 16.8% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 1 · CPU 0.0% · mem 75 MiB of 256 MiB (29%)
- **research** running · up 10m · restarts 1 · CPU 0.0% · mem 118 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 31m · restarts 0 · CPU 0.9% · mem 65 MiB of 256 MiB (25%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 632814b (code 36ab87b) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-15 11:49 UTC (0m ago) · HEAD last moved 10-15 11:39 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 36ab87b · dashboard 7d3ab9f · lab-api 36ab87b · lab-sync 36ab87b · research 36ab87b · trader a21d698 · main's code 36ab87b

## Cron
- lab_ops: last 10-15 11:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 11:50 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-15 11:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 11:49 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader ccb8d8398118 · Lab ccb8d8398118 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 11:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T11:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"36ab87b","commit":"632814b","head_moved":"2026-10-15T11:39:25+00:00","last_fetch":"2026-10-15T11:49:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"36ab87b","dashboard":"7d3ab9f","lab-api":"36ab87b","lab-sync":"36ab87b","research":"36ab87b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":409.6,"restarts":1,"service":"analyzer","state":"running","uptime_s":626},{"commit":null,"cpu_pct":12.82,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":405132},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.4,"restarts":0,"service":"db","state":"running","uptime_s":319119},{"commit":null,"cpu_pct":4.27,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":572.6,"restarts":0,"service":"harvester","state":"running","uptime_s":48410},{"commit":null,"cpu_pct":16.75,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":587},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":74.9,"restarts":1,"service":"lab-sync","state":"running","uptime_s":645},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":117.8,"restarts":1,"service":"research","state":"running","uptime_s":605},{"commit":"a21d6984b525","cpu_pct":0.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.6,"restarts":0,"service":"trader","state":"running","uptime_s":1913}],"cron":{"lab_ops":{"at":"2026-10-15T11:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T11:50:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-15T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T11:49:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ccb8d8398118","bundle_pending":null,"lab_bundle":"ccb8d8398118","last_ok":"2026-10-15T11:49:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
