# VPS · 2026-10-16 06:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1m · restarts 10 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 11h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 11h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 1h 58m · restarts 2 · CPU 17.1% · mem 374 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 4m · restarts 10 · CPU 1.5% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 5m · restarts 10 · CPU 0.1% · mem 80 MiB of 256 MiB (31%)
- **research** running · up 4m · restarts 10 · CPU 107.8% · mem 832 MiB of 5632 MiB (15%)
- **trader** running (healthy) · up 19h 20m · restarts 0 · CPU 0.9% · mem 95 MiB of 256 MiB (37%)

## Disk
- data/: 5.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.8 of 95.8 GB used

## Checkout
- main @ f349414 (code a0df5c9) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-16 06:38 UTC (0m ago) · HEAD last moved 10-16 06:33 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer a0df5c9 · dashboard 7d3ab9f · lab-api a0df5c9 · lab-sync a0df5c9 · research a0df5c9 · trader a21d698 · main's code a0df5c9

## Cron
- lab_ops: last 10-16 06:38 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-16 06:35 UTC (4m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-16 06:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 06:38 UTC (0m ago)) · broker connected · 2 position(s), 0 order(s)
- bundle: Trader a1969a0a8b32 · Lab a1969a0a8b32 · the same

## Research
- ON (default: default on) · queue 377 task(s), about 0.1 h · status 10-16 06:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T06:39:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"a0df5c9","commit":"f349414","head_moved":"2026-10-16T06:33:22+00:00","last_fetch":"2026-10-16T06:38:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a0df5c9","dashboard":"7d3ab9f","lab-api":"a0df5c9","lab-sync":"a0df5c9","research":"a0df5c9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":10,"service":"analyzer","state":"running","uptime_s":115},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":472873},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":386860},{"commit":null,"cpu_pct":17.09,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":374.2,"restarts":2,"service":"harvester","state":"running","uptime_s":7097},{"commit":null,"cpu_pct":1.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":296},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":80.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":350},{"commit":null,"cpu_pct":107.84,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":832.4,"restarts":10,"service":"research","state":"running","uptime_s":261},{"commit":"a21d6984b525","cpu_pct":0.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.9,"restarts":0,"service":"trader","state":"running","uptime_s":69654}],"cron":{"lab_ops":{"at":"2026-10-16T06:38:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-16T06:35:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-16T06:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":377,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T06:38:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a1969a0a8b32","bundle_pending":null,"lab_bundle":"a1969a0a8b32","last_ok":"2026-10-16T06:38:34+00:00","mode":"<hidden>","online":true,"orders":0,"positions":2,"role":"primary"}}
```
