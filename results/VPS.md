# VPS · 2026-10-17 00:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 4 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 6d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 5d 5h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 21m · restarts 1 · CPU 1.9% · mem 482 MiB of 1024 MiB (47%)
- **lab-api** running (healthy) · up 10m · restarts 4 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 4 · CPU 0.0% · mem 81 MiB of 256 MiB (32%)
- **research** running · up 9m · restarts 4 · CPU 410.1% · mem 1134 MiB of 4608 MiB (25%)
- **trader** running (healthy) · up 12h 58m · restarts 0 · CPU 0.3% · mem 161 MiB of 256 MiB (63%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ f8eeb0b (code ca6dac8) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-17 00:36 UTC (0m ago) · HEAD last moved 10-17 00:26 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer ca6dac8 · dashboard 7d3ab9f · lab-api ca6dac8 · lab-sync ca6dac8 · research ca6dac8 · trader a21d698 · main's code ca6dac8

## Cron
- lab_ops: last 10-17 00:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-17 00:35 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-17 00:07 UTC (29m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-17 00:36 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 92241d3faea2 · Lab 92241d3faea2 · the same

## Research
- ON (default: default on) · queue 504 task(s), about 0.4 h · status 10-17 00:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-17T00:37:02+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"ca6dac8","commit":"f8eeb0b","head_moved":"2026-10-17T00:26:22+00:00","last_fetch":"2026-10-17T00:36:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ca6dac8","dashboard":"7d3ab9f","lab-api":"ca6dac8","lab-sync":"ca6dac8","research":"ca6dac8","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":375},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":537552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.5,"restarts":0,"service":"db","state":"running","uptime_s":451538},{"commit":null,"cpu_pct":1.94,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":481.6,"restarts":1,"service":"harvester","state":"running","uptime_s":1305},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":623},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":80.9,"restarts":4,"service":"lab-sync","state":"running","uptime_s":648},{"commit":null,"cpu_pct":410.07,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":1133.6,"restarts":4,"service":"research","state":"running","uptime_s":575},{"commit":"a21d6984b525","cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":161.0,"restarts":0,"service":"trader","state":"running","uptime_s":46696}],"cron":{"lab_ops":{"at":"2026-10-17T00:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-17T00:35:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-17T00:07:05+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.4,"queue_tasks":504,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-17T00:36:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"92241d3faea2","bundle_pending":null,"lab_bundle":"92241d3faea2","last_ok":"2026-10-17T00:36:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
