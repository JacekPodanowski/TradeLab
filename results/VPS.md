# VPS · 2026-10-27 13:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 12m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 16m · restarts 42 · CPU 0.4% · mem 95 MiB of 256 MiB (37%)
- **db** running (healthy) · up 8d 20h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 17m · restarts 3 · CPU 12.2% · mem 383 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 16m · restarts 7 · CPU 4.8% · mem 68 MiB of 192 MiB (36%)
- **lab-sync** running · up 1h 16m · restarts 7 · CPU 1.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 1h 16m · restarts 7 · CPU 0.0% · mem 387 MiB of 4096 MiB (9%)
- **trader** running (healthy) · up 23h 46m · restarts 0 · CPU 4.5% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 3f1fd45 (code 6e5fe96) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-27 13:13 UTC (0m ago) · HEAD last moved 10-27 13:00 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 6e5fe96 · dashboard 6e5fe96 · lab-api 6e5fe96 · lab-sync 6e5fe96 · research 6e5fe96 · trader efc9857 · main's code 6e5fe96

## Cron
- lab_ops: last 10-27 13:13 UTC (0m ago), exit 0, 3.8 s
- lab_watchdog: last 10-27 13:10 UTC (3m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-27 13:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 13:13 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 010a0089b880 · Lab 010a0089b880 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 13:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T13:14:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"6e5fe96","commit":"3f1fd45","head_moved":"2026-10-27T13:00:29+00:00","last_fetch":"2026-10-27T13:13:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"6e5fe96","dashboard":"6e5fe96","lab-api":"6e5fe96","lab-sync":"6e5fe96","research":"6e5fe96","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.1,"restarts":7,"service":"analyzer","state":"running","uptime_s":4375},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":766118},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":95.3,"restarts":42,"service":"dashboard","state":"running","uptime_s":4569},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.6,"restarts":0,"service":"db","state":"running","uptime_s":766118},{"commit":null,"cpu_pct":12.25,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":383.4,"restarts":3,"service":"harvester","state":"running","uptime_s":1028},{"commit":null,"cpu_pct":4.75,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":68.4,"restarts":7,"service":"lab-api","state":"running","uptime_s":4566},{"commit":null,"cpu_pct":0.97,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":120.2,"restarts":7,"service":"lab-sync","state":"running","uptime_s":4613},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":387.4,"restarts":7,"service":"research","state":"running","uptime_s":4588},{"commit":"efc9857b8379","cpu_pct":4.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.9,"restarts":0,"service":"trader","state":"running","uptime_s":85584}],"cron":{"lab_ops":{"at":"2026-10-27T13:13:06+00:00","exit":0,"seconds":3.8},"lab_watchdog":{"at":"2026-10-27T13:10:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-27T13:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T13:14:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"010a0089b880","bundle_pending":null,"lab_bundle":"010a0089b880","last_ok":"2026-10-27T13:13:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
