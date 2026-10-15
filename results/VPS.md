# VPS · 2026-10-15 12:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10m · restarts 2 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 17h · restarts 0 · CPU 3.7% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 17h · restarts 0 · CPU 0.0% · mem 30 MiB of 320 MiB (9%)
- **harvester** running · up 7m · restarts 1 · CPU 8.4% · mem 387 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 9m · restarts 2 · CPU 0.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 10m · restarts 2 · CPU 0.0% · mem 78 MiB of 256 MiB (31%)
- **research** running · up 9m · restarts 2 · CPU 460.3% · mem 1352 MiB of 5632 MiB (24%)
- **trader** running (healthy) · up 1h 13m · restarts 0 · CPU 25.2% · mem 86 MiB of 256 MiB (33%)

## Disk
- data/: 5.53 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ 8e109dc (code 736718d) · behind main 1 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-15 12:31 UTC (0m ago) · HEAD last moved 10-15 12:21 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 736718d · dashboard 7d3ab9f · lab-api 736718d · lab-sync 736718d · research 736718d · trader a21d698 · main's code 736718d

## Cron
- lab_ops: last 10-15 12:31 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 12:30 UTC (1m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-15 12:07 UTC (25m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 12:31 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 201a9f34df05 · Lab a9ff2c405386 · **DIFFERENT**

## Research
- ON (default: default on) · queue 1093 task(s), about 1.2 h · status 10-15 12:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T12:32:01+00:00","checkout":{"behind":1,"branch":"main","changed":9,"code_commit":"736718d","commit":"8e109dc","head_moved":"2026-10-15T12:21:38+00:00","last_fetch":"2026-10-15T12:31:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"736718d","dashboard":"7d3ab9f","lab-api":"736718d","lab-sync":"736718d","research":"736718d","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":2,"service":"analyzer","state":"running","uptime_s":630},{"commit":null,"cpu_pct":3.74,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":407651},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.0,"restarts":0,"service":"db","state":"running","uptime_s":321638},{"commit":null,"cpu_pct":8.36,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":387.2,"restarts":1,"service":"harvester","state":"running","uptime_s":431},{"commit":null,"cpu_pct":0.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":580},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":78.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":633},{"commit":null,"cpu_pct":460.34,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1351.7,"restarts":2,"service":"research","state":"running","uptime_s":549},{"commit":"a21d6984b525","cpu_pct":25.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":85.6,"restarts":0,"service":"trader","state":"running","uptime_s":4432}],"cron":{"lab_ops":{"at":"2026-10-15T12:31:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T12:30:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-15T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.53,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":1.2,"queue_tasks":1093,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T12:32:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"201a9f34df05","bundle_pending":null,"lab_bundle":"a9ff2c405386","last_ok":"2026-10-15T12:31:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
