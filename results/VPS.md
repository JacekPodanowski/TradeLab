# VPS · 2026-10-22 12:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12m · restarts 3 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 20h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 12m · restarts 25 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 20h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 24m · restarts 11 · CPU 2.1% · mem 384 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 12m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 12m · restarts 3 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 12m · restarts 3 · CPU 0.0% · mem 211 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 2h 6m · restarts 0 · CPU 2.9% · mem 186 MiB of 512 MiB (36%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 8fe18cf (code 85912dc) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-22 12:27 UTC (0m ago) · HEAD last moved 10-22 12:15 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 85912dc · dashboard 85912dc · lab-api 85912dc · lab-sync 85912dc · research 85912dc · trader efc9857 · main's code 85912dc

## Cron
- lab_ops: last 10-22 12:27 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-22 12:25 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-22 12:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 12:27 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 12:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T12:28:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"85912dc","commit":"8fe18cf","head_moved":"2026-10-22T12:15:22+00:00","last_fetch":"2026-10-22T12:27:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"85912dc","dashboard":"85912dc","lab-api":"85912dc","lab-sync":"85912dc","research":"85912dc","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":3,"service":"analyzer","state":"running","uptime_s":734},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":331360},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":25,"service":"dashboard","state":"running","uptime_s":762},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":331360},{"commit":null,"cpu_pct":2.08,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":384.0,"restarts":11,"service":"harvester","state":"running","uptime_s":5084},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":762},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":101.6,"restarts":3,"service":"lab-sync","state":"running","uptime_s":769},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":210.9,"restarts":3,"service":"research","state":"running","uptime_s":753},{"commit":"efc9857b8379","cpu_pct":2.94,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":186.0,"restarts":0,"service":"trader","state":"running","uptime_s":7576}],"cron":{"lab_ops":{"at":"2026-10-22T12:27:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-22T12:25:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-22T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T12:27:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T12:27:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
