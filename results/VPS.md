# VPS · 2026-10-15 12:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 41m · restarts 1 · CPU 0.0% · mem 404 MiB of 1536 MiB (26%)
- **autoheal** running (healthy) · up 4d 17h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (10%)
- **harvester** running · up 13h 57m · restarts 0 · CPU 6.4% · mem 541 MiB of 1024 MiB (53%)
- **lab-api** running (healthy) · up 40m · restarts 1 · CPU 1.6% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 41m · restarts 1 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 41m · restarts 1 · CPU 95.9% · mem 142 MiB of 5632 MiB (3%)
- **trader** running (healthy) · up 1h 2m · restarts 0 · CPU 0.3% · mem 73 MiB of 256 MiB (29%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ 086b1aa (code 36ab87b) · behind main 4 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-15 12:20 UTC (0m ago) · HEAD last moved 10-15 12:10 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 36ab87b · dashboard 7d3ab9f · lab-api 36ab87b · lab-sync 36ab87b · research 36ab87b · trader a21d698 · main's code 36ab87b

## Cron
- lab_ops: last 10-15 12:20 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-15 12:20 UTC (0m ago), exit 0, 6.6 s
- trader_autodeploy: last 10-15 12:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 12:20 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader ccb8d8398118 · Lab ccb8d8398118 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-15 12:20 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T12:21:03+00:00","checkout":{"behind":4,"branch":"main","changed":2,"code_commit":"36ab87b","commit":"086b1aa","head_moved":"2026-10-15T12:10:47+00:00","last_fetch":"2026-10-15T12:20:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"36ab87b","dashboard":"7d3ab9f","lab-api":"36ab87b","lab-sync":"36ab87b","research":"36ab87b","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":403.6,"restarts":1,"service":"analyzer","state":"running","uptime_s":2486},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":406993},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.4,"restarts":0,"service":"db","state":"running","uptime_s":320980},{"commit":null,"cpu_pct":6.42,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":541.0,"restarts":0,"service":"harvester","state":"running","uptime_s":50271},{"commit":null,"cpu_pct":1.55,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":1,"service":"lab-api","state":"running","uptime_s":2447},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.2,"restarts":1,"service":"lab-sync","state":"running","uptime_s":2505},{"commit":null,"cpu_pct":95.93,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":141.6,"restarts":1,"service":"research","state":"running","uptime_s":2466},{"commit":"a21d6984b525","cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":73.2,"restarts":0,"service":"trader","state":"running","uptime_s":3774}],"cron":{"lab_ops":{"at":"2026-10-15T12:20:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-15T12:20:08+00:00","exit":0,"seconds":6.6},"trader_autodeploy":{"at":"2026-10-15T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T12:20:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ccb8d8398118","bundle_pending":null,"lab_bundle":"ccb8d8398118","last_ok":"2026-10-15T12:20:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
