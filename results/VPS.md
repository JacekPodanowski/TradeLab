# VPS · 2026-10-25 17:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 19m · restarts 11 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 1h · restarts 0 · CPU 6.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 19m · restarts 33 · CPU 0.8% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 7d 1h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 21m · restarts 87 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 3h 19m · restarts 11 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 3h 19m · restarts 11 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 3h 19m · restarts 11 · CPU 112.4% · mem 342 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 2.2% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.6 of 95.8 GB used

## Checkout
- main @ ce87b7a (code 47250a8) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-25 17:34 UTC (0m ago) · HEAD last moved 10-25 17:34 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 17:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 17:35 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-25 17:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 17:34 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 56881106da0a · Lab 56881106da0a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 17:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T17:35:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"47250a8","commit":"ce87b7a","head_moved":"2026-10-25T17:34:13+00:00","last_fetch":"2026-10-25T17:34:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.0,"restarts":11,"service":"analyzer","state":"running","uptime_s":11950},{"commit":null,"cpu_pct":6.06,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":608980},{"commit":null,"cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":33,"service":"dashboard","state":"running","uptime_s":11955},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.7,"restarts":0,"service":"db","state":"running","uptime_s":608980},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":87,"service":"harvester","state":"running","uptime_s":1300},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":11,"service":"lab-api","state":"running","uptime_s":11947},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.3,"restarts":11,"service":"lab-sync","state":"running","uptime_s":11997},{"commit":null,"cpu_pct":112.42,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":342.5,"restarts":11,"service":"research","state":"running","uptime_s":11981},{"commit":"efc9857b8379","cpu_pct":2.25,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.8,"restarts":0,"service":"trader","state":"running","uptime_s":285195}],"cron":{"lab_ops":{"at":"2026-10-25T17:34:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T17:35:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-25T17:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T17:34:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"56881106da0a","bundle_pending":null,"lab_bundle":"56881106da0a","last_ok":"2026-10-25T17:34:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
