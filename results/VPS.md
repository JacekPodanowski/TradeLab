# VPS · 2026-10-17 10:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 4m · restarts 6 · CPU 0.0% · mem 73 MiB of 1536 MiB (5%)
- **autoheal** running (healthy) · up 6d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 15h · restarts 0 · CPU 0.0% · mem 33 MiB of 320 MiB (10%)
- **harvester** running · up 2h 0m · restarts 4 · CPU 3.8% · mem 399 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 4h 7m · restarts 6 · CPU 0.3% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 7m · restarts 6 · CPU 0.0% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 4h 5m · restarts 6 · CPU 464.8% · mem 2015 MiB of 4608 MiB (44%)
- **trader** running (healthy) · up 22h 51m · restarts 0 · CPU 41.7% · mem 200 MiB of 256 MiB (78%)

## Disk
- data/: 5.88 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.7 of 95.8 GB used

## Checkout
- main @ ba50361 (code eae3e96) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-17 10:29 UTC (0m ago) · HEAD last moved 10-17 10:19 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer eae3e96 · dashboard 7d3ab9f · lab-api eae3e96 · lab-sync eae3e96 · research eae3e96 · trader a21d698 · main's code eae3e96

## Cron
- lab_ops: last 10-17 10:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 10:30 UTC (0m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-17 10:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 10:29 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader a4683cb7e1d5 · Lab a4683cb7e1d5 · the same

## Research
- ON (default: default on) · queue 52 task(s), about 0.0 h · status 10-17 10:30 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T10:30:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"eae3e96","commit":"ba50361","head_moved":"2026-10-17T10:19:24+00:00","last_fetch":"2026-10-17T10:29:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"eae3e96","dashboard":"7d3ab9f","lab-api":"eae3e96","lab-sync":"eae3e96","research":"eae3e96","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":72.8,"restarts":6,"service":"analyzer","state":"running","uptime_s":14653},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":573132},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":33.0,"restarts":0,"service":"db","state":"running","uptime_s":487118},{"commit":null,"cpu_pct":3.84,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":398.6,"restarts":4,"service":"harvester","state":"running","uptime_s":7256},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":6,"service":"lab-api","state":"running","uptime_s":14823},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.8,"restarts":6,"service":"lab-sync","state":"running","uptime_s":14825},{"commit":null,"cpu_pct":464.81,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":2015.2,"restarts":6,"service":"research","state":"running","uptime_s":14752},{"commit":"a21d6984b525","cpu_pct":41.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":199.7,"restarts":0,"service":"trader","state":"running","uptime_s":82277}],"cron":{"lab_ops":{"at":"2026-10-17T10:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T10:30:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-17T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.88,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":52,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T10:30:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4683cb7e1d5","bundle_pending":null,"lab_bundle":"a4683cb7e1d5","last_ok":"2026-10-17T10:29:48+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
