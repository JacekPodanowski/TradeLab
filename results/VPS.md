# VPS · 2026-10-26 04:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 14h 33m · restarts 11 · CPU 0.0% · mem 166 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 7d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 14h 33m · restarts 33 · CPU 0.2% · mem 69 MiB of 192 MiB (36%)
- **db** running (healthy) · up 7d 12h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 1m · restarts 102 · CPU 1.9% · mem 392 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 14h 33m · restarts 11 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 14h 33m · restarts 11 · CPU 0.0% · mem 151 MiB of 256 MiB (59%)
- **research** running · up 14h 33m · restarts 11 · CPU 0.0% · mem 512 MiB of 6144 MiB (8%)
- **trader** running (healthy) · up 3d 18h · restarts 0 · CPU 1.4% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.8 of 95.8 GB used

## Checkout
- main @ 1188a4e (code 47250a8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 04:48 UTC (0m ago) · HEAD last moved 10-26 04:42 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-26 04:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 04:45 UTC (4m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-26 04:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 04:48 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader bcff8669eeb7 · Lab bcff8669eeb7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 04:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T04:49:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"47250a8","commit":"1188a4e","head_moved":"2026-10-26T04:42:20+00:00","last_fetch":"2026-10-26T04:48:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":166.4,"restarts":11,"service":"analyzer","state":"running","uptime_s":52388},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":649419},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":69.0,"restarts":33,"service":"dashboard","state":"running","uptime_s":52394},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.1,"restarts":0,"service":"db","state":"running","uptime_s":649419},{"commit":null,"cpu_pct":1.85,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":391.7,"restarts":102,"service":"harvester","state":"running","uptime_s":118},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.7,"restarts":11,"service":"lab-api","state":"running","uptime_s":52386},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":150.8,"restarts":11,"service":"lab-sync","state":"running","uptime_s":52436},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":512.2,"restarts":11,"service":"research","state":"running","uptime_s":52420},{"commit":"efc9857b8379","cpu_pct":1.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":207.3,"restarts":0,"service":"trader","state":"running","uptime_s":325634}],"cron":{"lab_ops":{"at":"2026-10-26T04:48:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T04:45:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-26T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T04:48:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bcff8669eeb7","bundle_pending":null,"lab_bundle":"bcff8669eeb7","last_ok":"2026-10-26T04:48:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
