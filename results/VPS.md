# VPS · 2026-10-16 00:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 8 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 5h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 1h 25m · restarts 1 · CPU 96.7% · mem 503 MiB of 1024 MiB (49%)
- **lab-api** running (healthy) · up 20m · restarts 8 · CPU 107.7% · mem 74 MiB of 256 MiB (29%)
- **lab-sync** running · up 20m · restarts 8 · CPU 0.1% · mem 85 MiB of 256 MiB (33%)
- **research** running · up 19m · restarts 8 · CPU 258.5% · mem 1404 MiB of 5632 MiB (25%)
- **trader** running (healthy) · up 13h 31m · restarts 0 · CPU 72.9% · mem 85 MiB of 256 MiB (33%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ 7ce054e (code c6893e2) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-16 00:49 UTC (0m ago) · HEAD last moved 10-16 00:45 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer c6893e2 · dashboard 7d3ab9f · lab-api c6893e2 · lab-sync c6893e2 · research c6893e2 · trader a21d698 · main's code c6893e2

## Cron
- lab_ops: last 10-16 00:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 00:50 UTC (0m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-16 00:07 UTC (42m ago), exit 0, 5.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 00:49 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 9fa3eab8e35a · Lab 9fa3eab8e35a · the same

## Research
- ON (default: default on) · queue 91 task(s), about 0.0 h · status 10-16 00:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T00:50:04+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"c6893e2","commit":"7ce054e","head_moved":"2026-10-16T00:45:00+00:00","last_fetch":"2026-10-16T00:49:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c6893e2","dashboard":"7d3ab9f","lab-api":"c6893e2","lab-sync":"c6893e2","research":"c6893e2","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":8,"service":"analyzer","state":"running","uptime_s":1104},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":451934},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.1,"restarts":0,"service":"db","state":"running","uptime_s":365920},{"commit":null,"cpu_pct":96.65,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":503.3,"restarts":1,"service":"harvester","state":"running","uptime_s":5148},{"commit":null,"cpu_pct":107.73,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.1,"restarts":8,"service":"lab-api","state":"running","uptime_s":1230},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":84.8,"restarts":8,"service":"lab-sync","state":"running","uptime_s":1258},{"commit":null,"cpu_pct":258.53,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1403.9,"restarts":8,"service":"research","state":"running","uptime_s":1179},{"commit":"a21d6984b525","cpu_pct":72.89,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.2,"restarts":0,"service":"trader","state":"running","uptime_s":48715}],"cron":{"lab_ops":{"at":"2026-10-16T00:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T00:50:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-16T00:07:07+00:00","exit":0,"seconds":5.1}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":91,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T00:49:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9fa3eab8e35a","bundle_pending":null,"lab_bundle":"9fa3eab8e35a","last_ok":"2026-10-16T00:49:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
