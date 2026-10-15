# VPS · 2026-10-15 13:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19m · restarts 5 · CPU 0.0% · mem 47 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 4d 18h · restarts 0 · CPU 3.0% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 3d 18h · restarts 0 · CPU 0.0% · mem 31 MiB of 320 MiB (10%)
- **harvester** running · up 1h 1m · restarts 1 · CPU 3.5% · mem 447 MiB of 1024 MiB (44%)
- **lab-api** running (healthy) · up 0m · restarts 6 · CPU 0.2% · mem 59 MiB of 256 MiB (23%)
- **lab-sync** running · up 0m · restarts 6 · CPU 0.0% · mem 71 MiB of 256 MiB (28%)
- **research** running · up 20m · restarts 5 · CPU 407.1% · mem 1346 MiB of 5632 MiB (24%)
- **trader** running (healthy) · up 2h 7m · restarts 0 · CPU 0.7% · mem 94 MiB of 256 MiB (37%)

## Disk
- data/: 5.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.6 of 95.8 GB used

## Checkout
- main @ fdb143d (code b791ad8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-15 13:26 UTC (0m ago) · HEAD last moved 10-15 13:25 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer dc78aa9 · dashboard 7d3ab9f · lab-api b791ad8 · lab-sync b791ad8 · research dc78aa9 · trader a21d698 · main's code b791ad8

## Cron
- lab_ops: last 10-15 13:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-15 13:25 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-15 13:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-15 13:25 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader c17138517666 · Lab c17138517666 · the same

## Research
- ON (default: default on) · queue 585 task(s), about 0.2 h · status 10-15 13:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-15T13:26:07+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"b791ad8","commit":"fdb143d","head_moved":"2026-10-15T13:25:41+00:00","last_fetch":"2026-10-15T13:26:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"dc78aa9","dashboard":"7d3ab9f","lab-api":"b791ad8","lab-sync":"b791ad8","research":"dc78aa9","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.4,"restarts":5,"service":"analyzer","state":"running","uptime_s":1166},{"commit":null,"cpu_pct":3.03,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":410897},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":30.7,"restarts":0,"service":"db","state":"running","uptime_s":324883},{"commit":null,"cpu_pct":3.5,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":447.0,"restarts":1,"service":"harvester","state":"running","uptime_s":3677},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":59.3,"restarts":6,"service":"lab-api","state":"running","uptime_s":26},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":70.6,"restarts":6,"service":"lab-sync","state":"running","uptime_s":37},{"commit":null,"cpu_pct":407.11,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":1345.5,"restarts":5,"service":"research","state":"running","uptime_s":1256},{"commit":"a21d6984b525","cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.5,"restarts":0,"service":"trader","state":"running","uptime_s":7677}],"cron":{"lab_ops":{"at":"2026-10-15T13:25:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-15T13:25:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-15T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":585,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-15T13:26:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c17138517666","bundle_pending":null,"lab_bundle":"c17138517666","last_ok":"2026-10-15T13:25:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
