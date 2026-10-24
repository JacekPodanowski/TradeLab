# VPS · 2026-10-24 19:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 24m · restarts 9 · CPU 109.2% · mem 101 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 26m · restarts 31 · CPU 5.7% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 3h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 7m · restarts 56 · CPU 2.9% · mem 407 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 5h 26m · restarts 9 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 27m · restarts 9 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 5h 26m · restarts 9 · CPU 3.4% · mem 309 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 9h · restarts 0 · CPU 27.7% · mem 223 MiB of 512 MiB (44%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 83512a5 (code c94e2b4) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 19:44 UTC (0m ago) · HEAD last moved 10-24 19:34 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 19:44 UTC (0m ago), exit 0, 2.2 s
- lab_watchdog: last 10-24 19:45 UTC (-1m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-24 19:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 19:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 19:45 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T19:45:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"c94e2b4","commit":"83512a5","head_moved":"2026-10-24T19:34:22+00:00","last_fetch":"2026-10-24T19:44:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":109.19,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":101.3,"restarts":9,"service":"analyzer","state":"running","uptime_s":19454},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":530379},{"commit":null,"cpu_pct":5.67,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":19591},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.2,"restarts":0,"service":"db","state":"running","uptime_s":530379},{"commit":null,"cpu_pct":2.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":407.3,"restarts":56,"service":"harvester","state":"running","uptime_s":449},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":19583},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.4,"restarts":9,"service":"lab-sync","state":"running","uptime_s":19624},{"commit":null,"cpu_pct":3.36,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":309.3,"restarts":9,"service":"research","state":"running","uptime_s":19585},{"commit":"efc9857b8379","cpu_pct":27.67,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":223.2,"restarts":0,"service":"trader","state":"running","uptime_s":206595}],"cron":{"lab_ops":{"at":"2026-10-24T19:44:04+00:00","exit":0,"seconds":2.2},"lab_watchdog":{"at":"2026-10-24T19:45:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-24T19:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T19:45:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T19:44:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
