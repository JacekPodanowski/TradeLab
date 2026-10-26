# VPS · 2026-10-26 07:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16h 45m · restarts 11 · CPU 0.0% · mem 166 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 7d 14h · restarts 0 · CPU 5.3% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 16h 45m · restarts 33 · CPU 0.3% · mem 69 MiB of 192 MiB (36%)
- **db** running (healthy) · up 7d 14h · restarts 0 · CPU 0.0% · mem 27 MiB of 128 MiB (21%)
- **harvester** running · up 9m · restarts 105 · CPU 2.0% · mem 381 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 16h 45m · restarts 11 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 16h 45m · restarts 11 · CPU 0.1% · mem 150 MiB of 256 MiB (58%)
- **research** running · up 16h 45m · restarts 11 · CPU 0.0% · mem 523 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 3d 20h · restarts 0 · CPU 4.8% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.8 of 95.8 GB used

## Checkout
- main @ 21e8de4 (code 47250a8) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 07:00 UTC (0m ago) · HEAD last moved 10-26 06:47 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-26 07:00 UTC (0m ago), exit 0, 3.0 s
- lab_watchdog: last 10-26 07:00 UTC (0m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-26 06:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 07:00 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader bcff8669eeb7 · Lab bcff8669eeb7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 07:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T07:01:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"47250a8","commit":"21e8de4","head_moved":"2026-10-26T06:47:55+00:00","last_fetch":"2026-10-26T07:00:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":166.4,"restarts":11,"service":"analyzer","state":"running","uptime_s":60308},{"commit":null,"cpu_pct":5.28,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":657338},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":68.6,"restarts":33,"service":"dashboard","state":"running","uptime_s":60313},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.6,"restarts":0,"service":"db","state":"running","uptime_s":657338},{"commit":null,"cpu_pct":2.05,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.6,"restarts":105,"service":"harvester","state":"running","uptime_s":591},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.7,"restarts":11,"service":"lab-api","state":"running","uptime_s":60305},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":149.5,"restarts":11,"service":"lab-sync","state":"running","uptime_s":60355},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":523.1,"restarts":11,"service":"research","state":"running","uptime_s":60339},{"commit":"efc9857b8379","cpu_pct":4.75,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.1,"restarts":0,"service":"trader","state":"running","uptime_s":333554}],"cron":{"lab_ops":{"at":"2026-10-26T07:00:04+00:00","exit":0,"seconds":3.0},"lab_watchdog":{"at":"2026-10-26T07:00:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-26T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T07:00:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bcff8669eeb7","bundle_pending":null,"lab_bundle":"bcff8669eeb7","last_ok":"2026-10-26T07:00:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
