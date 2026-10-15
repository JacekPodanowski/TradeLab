# VPS · 2026-10-15 12:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21m · restarts 1 · CPU 0.0% · mem 408 MiB of 1536 MiB (27%)
- **autoheal** running (healthy) · up 4d 16h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 16h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (10%)
- **harvester** running · up 13h 37m · restarts 0 · CPU 6.4% · mem 571 MiB of 1024 MiB (56%)
- **lab-api** running (healthy) · up 20m · restarts 1 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 1 · CPU 0.0% · mem 77 MiB of 256 MiB (30%)
- **research** running · up 21m · restarts 1 · CPU 101.8% · mem 130 MiB of 5632 MiB (2%)
- **trader** running (healthy) · up 42m · restarts 0 · CPU 0.3% · mem 76 MiB of 256 MiB (30%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 05b8196 (code 36ab87b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 12:00 UTC (0m ago) · HEAD last moved 10-15 11:55 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 36ab87b · dashboard 7d3ab9f · lab-api 36ab87b · lab-sync 36ab87b · research 36ab87b · trader a21d698 · main's code 36ab87b

## Cron
- lab_ops: last 10-15 12:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 12:00 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-15 11:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 12:00 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader ccb8d8398118 · Lab ccb8d8398118 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 12:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T12:01:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"36ab87b","commit":"05b8196","head_moved":"2026-10-15T11:55:05+00:00","last_fetch":"2026-10-15T12:00:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"36ab87b","dashboard":"7d3ab9f","lab-api":"36ab87b","lab-sync":"36ab87b","research":"36ab87b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":407.6,"restarts":1,"service":"analyzer","state":"running","uptime_s":1285},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":405792},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.4,"restarts":0,"service":"db","state":"running","uptime_s":319779},{"commit":null,"cpu_pct":6.42,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":571.2,"restarts":0,"service":"harvester","state":"running","uptime_s":49070},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":1246},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":76.9,"restarts":1,"service":"lab-sync","state":"running","uptime_s":1304},{"commit":null,"cpu_pct":101.8,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":129.5,"restarts":1,"service":"research","state":"running","uptime_s":1265},{"commit":"a21d6984b525","cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":76.0,"restarts":0,"service":"trader","state":"running","uptime_s":2573}],"cron":{"lab_ops":{"at":"2026-10-15T12:00:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T12:00:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-15T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T12:00:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ccb8d8398118","bundle_pending":null,"lab_bundle":"ccb8d8398118","last_ok":"2026-10-15T12:00:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
