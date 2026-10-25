# VPS · 2026-10-25 13:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 13m · restarts 10 · CPU 0.0% · mem 84 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 11h 17m · restarts 32 · CPU 0.3% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 6d 21h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 20m · restarts 81 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 11h 17m · restarts 10 · CPU 0.2% · mem 19 MiB of 256 MiB (8%)
- **lab-sync** running · up 11h 18m · restarts 10 · CPU 0.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 11h 16m · restarts 10 · CPU 0.0% · mem 576 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 3d 3h · restarts 0 · CPU 7.9% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ a2cf4a5 (code 2a3e73b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 13:28 UTC (0m ago) · HEAD last moved 10-25 13:16 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 13:28 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-25 13:25 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-25 13:07 UTC (21m ago), exit 0, 4.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 13:28 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 13:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T13:29:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2a3e73b","commit":"a2cf4a5","head_moved":"2026-10-25T13:16:12+00:00","last_fetch":"2026-10-25T13:28:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":83.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":40385},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":594218},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.3,"restarts":32,"service":"dashboard","state":"running","uptime_s":40673},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.9,"restarts":0,"service":"db","state":"running","uptime_s":594218},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":81,"service":"harvester","state":"running","uptime_s":1252},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.2,"restarts":10,"service":"lab-api","state":"running","uptime_s":40663},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.3,"restarts":10,"service":"lab-sync","state":"running","uptime_s":40680},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":576.5,"restarts":10,"service":"research","state":"running","uptime_s":40616},{"commit":"efc9857b8379","cpu_pct":7.89,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.8,"restarts":0,"service":"trader","state":"running","uptime_s":270434}],"cron":{"lab_ops":{"at":"2026-10-25T13:28:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-25T13:25:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-25T13:07:06+00:00","exit":0,"seconds":4.8}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T13:28:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T13:28:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
