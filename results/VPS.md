# VPS · 2026-10-24 18:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 18m · restarts 9 · CPU 0.0% · mem 73 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 2h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 20m · restarts 31 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 2h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 23m · restarts 54 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 4h 20m · restarts 9 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 21m · restarts 9 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 4h 20m · restarts 9 · CPU 0.0% · mem 301 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 8h · restarts 0 · CPU 15.6% · mem 223 MiB of 512 MiB (44%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.2 of 95.8 GB used

## Checkout
- main @ 276b9b6 (code c94e2b4) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 18:39 UTC (-1m ago) · HEAD last moved 10-24 18:30 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 18:38 UTC (0m ago), exit 0, 1.2 s
- lab_watchdog: last 10-24 18:35 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-24 18:07 UTC (31m ago), exit 0, 4.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 18:38 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 18:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T18:39:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"c94e2b4","commit":"276b9b6","head_moved":"2026-10-24T18:30:36+00:00","last_fetch":"2026-10-24T18:39:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.2,"restarts":9,"service":"analyzer","state":"running","uptime_s":15492},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":526418},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":15629},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.8,"restarts":0,"service":"db","state":"running","uptime_s":526418},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":54,"service":"harvester","state":"running","uptime_s":1417},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":9,"service":"lab-api","state":"running","uptime_s":15622},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.8,"restarts":9,"service":"lab-sync","state":"running","uptime_s":15662},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":301.4,"restarts":9,"service":"research","state":"running","uptime_s":15624},{"commit":"efc9857b8379","cpu_pct":15.63,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":223.2,"restarts":0,"service":"trader","state":"running","uptime_s":202633}],"cron":{"lab_ops":{"at":"2026-10-24T18:38:02+00:00","exit":0,"seconds":1.2},"lab_watchdog":{"at":"2026-10-24T18:35:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-24T18:07:06+00:00","exit":0,"seconds":4.5}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T18:38:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T18:38:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
