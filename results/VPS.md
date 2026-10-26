# VPS · 2026-10-26 01:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 44m · restarts 11 · CPU 0.0% · mem 164 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 7d 8h · restarts 0 · CPU 9.2% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10h 44m · restarts 33 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 7d 8h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 1h 37m · restarts 96 · CPU 8.1% · mem 454 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 10h 44m · restarts 11 · CPU 5.9% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 10h 44m · restarts 11 · CPU 0.0% · mem 138 MiB of 256 MiB (54%)
- **research** running · up 10h 44m · restarts 11 · CPU 0.3% · mem 424 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 3d 14h · restarts 0 · CPU 108.4% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.7 of 95.8 GB used

## Checkout
- main @ f179c61 (code 47250a8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 00:59 UTC (0m ago) · HEAD last moved 10-26 00:44 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-26 00:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 01:00 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-26 00:07 UTC (52m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 00:59 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader bcff8669eeb7 · Lab bcff8669eeb7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 00:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T01:00:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"47250a8","commit":"f179c61","head_moved":"2026-10-26T00:44:34+00:00","last_fetch":"2026-10-26T00:59:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.4,"restarts":11,"service":"analyzer","state":"running","uptime_s":38650},{"commit":null,"cpu_pct":9.15,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":635680},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.9,"restarts":33,"service":"dashboard","state":"running","uptime_s":38655},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.1,"restarts":0,"service":"db","state":"running","uptime_s":635680},{"commit":null,"cpu_pct":8.06,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":454.5,"restarts":96,"service":"harvester","state":"running","uptime_s":5839},{"commit":null,"cpu_pct":5.92,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":11,"service":"lab-api","state":"running","uptime_s":38647},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":137.9,"restarts":11,"service":"lab-sync","state":"running","uptime_s":38697},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":423.7,"restarts":11,"service":"research","state":"running","uptime_s":38681},{"commit":"efc9857b8379","cpu_pct":108.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.8,"restarts":0,"service":"trader","state":"running","uptime_s":311895}],"cron":{"lab_ops":{"at":"2026-10-26T00:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T01:00:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-26T00:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T00:59:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bcff8669eeb7","bundle_pending":null,"lab_bundle":"bcff8669eeb7","last_ok":"2026-10-26T00:59:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
