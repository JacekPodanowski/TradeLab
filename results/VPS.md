# VPS · 2026-10-15 12:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 3 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 17h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (9%)
- **harvester** running · up 18m · restarts 1 · CPU 11.8% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 10m · restarts 3 · CPU 0.3% · mem 61 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 3 · CPU 0.1% · mem 75 MiB of 256 MiB (29%)
- **research** running · up 10m · restarts 3 · CPU 115.2% · mem 1147 MiB of 5632 MiB (20%)
- **trader** running (healthy) · up 1h 24m · restarts 0 · CPU 48.0% · mem 86 MiB of 256 MiB (33%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 514177f (code 84250c0) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-15 12:42 UTC (0m ago) · HEAD last moved 10-15 12:38 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 84250c0 · dashboard 7d3ab9f · lab-api 84250c0 · lab-sync 84250c0 · research 84250c0 · trader a21d698 · main's code 84250c0

## Cron
- lab_ops: last 10-15 12:42 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-15 12:40 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-15 12:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 12:42 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 9474f3ab7a8e · Lab 9474f3ab7a8e · the same

## Research
- ON (default: default on) · queue 1063 task(s), about 0.7 h · status 10-15 12:42 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T12:43:02+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"84250c0","commit":"514177f","head_moved":"2026-10-15T12:38:40+00:00","last_fetch":"2026-10-15T12:42:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"84250c0","dashboard":"7d3ab9f","lab-api":"84250c0","lab-sync":"84250c0","research":"84250c0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":3,"service":"analyzer","state":"running","uptime_s":388},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":408312},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.2,"restarts":0,"service":"db","state":"running","uptime_s":322299},{"commit":null,"cpu_pct":11.77,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":385.9,"restarts":1,"service":"harvester","state":"running","uptime_s":1093},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.4,"restarts":3,"service":"lab-api","state":"running","uptime_s":636},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":75.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":649},{"commit":null,"cpu_pct":115.18,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1146.9,"restarts":3,"service":"research","state":"running","uptime_s":633},{"commit":"a21d6984b525","cpu_pct":48.0,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.7,"restarts":0,"service":"trader","state":"running","uptime_s":5093}],"cron":{"lab_ops":{"at":"2026-10-15T12:42:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-15T12:40:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-15T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.7,"queue_tasks":1063,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T12:42:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9474f3ab7a8e","bundle_pending":null,"lab_bundle":"9474f3ab7a8e","last_ok":"2026-10-15T12:42:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
