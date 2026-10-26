# VPS · 2026-10-26 01:22 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 6m · restarts 11 · CPU 0.0% · mem 164 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 7d 8h · restarts 0 · CPU 8.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 11h 6m · restarts 33 · CPU 1.0% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 7d 8h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 1h 59m · restarts 96 · CPU 5.3% · mem 422 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 11h 6m · restarts 11 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 11h 6m · restarts 11 · CPU 0.0% · mem 141 MiB of 256 MiB (55%)
- **research** running · up 11h 6m · restarts 11 · CPU 0.0% · mem 435 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 3d 15h · restarts 0 · CPU 6.0% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.7 of 95.8 GB used

## Checkout
- main @ 833a267 (code 47250a8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-26 01:22 UTC (0m ago) · HEAD last moved 10-26 01:16 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-26 01:21 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-26 01:20 UTC (1m ago), exit 0, 6.2 s
- trader_autodeploy: last 10-26 01:07 UTC (15m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 01:21 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader bcff8669eeb7 · Lab bcff8669eeb7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 01:21 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T01:22:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"47250a8","commit":"833a267","head_moved":"2026-10-26T01:16:44+00:00","last_fetch":"2026-10-26T01:22:00+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.4,"restarts":11,"service":"analyzer","state":"running","uptime_s":39970},{"commit":null,"cpu_pct":8.1,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":637000},{"commit":null,"cpu_pct":0.97,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.9,"restarts":33,"service":"dashboard","state":"running","uptime_s":39976},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.8,"restarts":0,"service":"db","state":"running","uptime_s":637000},{"commit":null,"cpu_pct":5.33,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":421.8,"restarts":96,"service":"harvester","state":"running","uptime_s":7160},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":11,"service":"lab-api","state":"running","uptime_s":39968},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":141.1,"restarts":11,"service":"lab-sync","state":"running","uptime_s":40018},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":435.3,"restarts":11,"service":"research","state":"running","uptime_s":40002},{"commit":"efc9857b8379","cpu_pct":6.01,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.4,"restarts":0,"service":"trader","state":"running","uptime_s":313216}],"cron":{"lab_ops":{"at":"2026-10-26T01:21:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-26T01:20:08+00:00","exit":0,"seconds":6.2},"trader_autodeploy":{"at":"2026-10-26T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T01:21:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bcff8669eeb7","bundle_pending":null,"lab_bundle":"bcff8669eeb7","last_ok":"2026-10-26T01:21:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
