# VPS · 2026-10-16 02:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 43m · restarts 9 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 6h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 6h · restarts 0 · CPU 9.7% · mem 22 MiB of 320 MiB (7%)
- **harvester** running · up 2h 35m · restarts 1 · CPU 89.5% · mem 593 MiB of 1024 MiB (58%)
- **lab-api** running (healthy) · up 43m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 43m · restarts 9 · CPU 0.0% · mem 81 MiB of 256 MiB (32%)
- **research** running · up 41m · restarts 9 · CPU 464.0% · mem 3675 MiB of 5632 MiB (65%)
- **trader** running (healthy) · up 14h 41m · restarts 0 · CPU 40.9% · mem 93 MiB of 256 MiB (36%)

## Disk
- data/: 5.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ a366ca0 (code 06bbd01) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 10-16 01:59 UTC (0m ago) · HEAD last moved 10-16 01:48 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 06bbd01 · dashboard 7d3ab9f · lab-api 06bbd01 · lab-sync 06bbd01 · research 06bbd01 · trader a21d698 · main's code 06bbd01

## Cron
- lab_ops: last 10-16 01:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 02:00 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-16 01:07 UTC (52m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 01:59 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 81d8284f5c37 · Lab 81d8284f5c37 · the same

## Research
- ON (default: default on) · queue 6 task(s), about 0.0 h · status 10-16 02:00 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T02:00:03+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"06bbd01","commit":"a366ca0","head_moved":"2026-10-16T01:48:38+00:00","last_fetch":"2026-10-16T01:59:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"06bbd01","dashboard":"7d3ab9f","lab-api":"06bbd01","lab-sync":"06bbd01","research":"06bbd01","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.7,"restarts":9,"service":"analyzer","state":"running","uptime_s":2599},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":456133},{"commit":null,"cpu_pct":9.74,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":21.5,"restarts":0,"service":"db","state":"running","uptime_s":370120},{"commit":null,"cpu_pct":89.5,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":592.8,"restarts":1,"service":"harvester","state":"running","uptime_s":9347},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":2602},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":80.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":2603},{"commit":null,"cpu_pct":464.03,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":3675.1,"restarts":9,"service":"research","state":"running","uptime_s":2516},{"commit":"a21d6984b525","cpu_pct":40.87,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":92.7,"restarts":0,"service":"trader","state":"running","uptime_s":52914}],"cron":{"lab_ops":{"at":"2026-10-16T01:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T02:00:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-16T01:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":5.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":6,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T02:00:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"81d8284f5c37","bundle_pending":null,"lab_bundle":"81d8284f5c37","last_ok":"2026-10-16T01:59:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
