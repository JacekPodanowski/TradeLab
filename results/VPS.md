# VPS · 2026-10-25 10:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 35m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 18h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 8h 39m · restarts 32 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **db** running (healthy) · up 6d 18h · restarts 0 · CPU 14.1% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 27m · restarts 77 · CPU 8.6% · mem 400 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 8h 39m · restarts 10 · CPU 0.3% · mem 19 MiB of 256 MiB (7%)
- **lab-sync** running · up 8h 40m · restarts 10 · CPU 0.5% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 8h 38m · restarts 10 · CPU 0.0% · mem 424 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 3d 0h · restarts 0 · CPU 2.4% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ 8b22ca6 (code 2a3e73b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 10:50 UTC (0m ago) · HEAD last moved 10-25 10:37 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 10:50 UTC (0m ago), exit 0, 4.0 s
- lab_watchdog: last 10-25 10:50 UTC (0m ago), exit 0, 3.4 s
- trader_autodeploy: last 10-25 10:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 10:50 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 10:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T10:51:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2a3e73b","commit":"8b22ca6","head_moved":"2026-10-25T10:37:53+00:00","last_fetch":"2026-10-25T10:50:31+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":77.0,"restarts":10,"service":"analyzer","state":"running","uptime_s":30905},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":584738},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.6,"restarts":32,"service":"dashboard","state":"running","uptime_s":31193},{"commit":null,"cpu_pct":14.05,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.8,"restarts":0,"service":"db","state":"running","uptime_s":584738},{"commit":null,"cpu_pct":8.61,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":399.5,"restarts":77,"service":"harvester","state":"running","uptime_s":1627},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":31183},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.1,"restarts":10,"service":"lab-sync","state":"running","uptime_s":31200},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":424.4,"restarts":10,"service":"research","state":"running","uptime_s":31136},{"commit":"efc9857b8379","cpu_pct":2.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.9,"restarts":0,"service":"trader","state":"running","uptime_s":260954}],"cron":{"lab_ops":{"at":"2026-10-25T10:50:05+00:00","exit":0,"seconds":4.0},"lab_watchdog":{"at":"2026-10-25T10:50:04+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-10-25T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T10:50:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T10:50:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
