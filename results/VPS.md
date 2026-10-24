# VPS · 2026-10-24 12:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 7m · restarts 8 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 5d 19h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 10m · restarts 30 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 19h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 17m · restarts 45 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 5h 10m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 11m · restarts 8 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 5h 11m · restarts 8 · CPU 0.0% · mem 323 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 2h · restarts 0 · CPU 1.0% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ c1602fd (code 4e85b5a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 12:22 UTC (0m ago) · HEAD last moved 10-24 12:12 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 12:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 12:20 UTC (2m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-24 12:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 12:22 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 12:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T12:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"4e85b5a","commit":"c1602fd","head_moved":"2026-10-24T12:12:13+00:00","last_fetch":"2026-10-24T12:22:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":18432},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":503860},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":30,"service":"dashboard","state":"running","uptime_s":18648},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.6,"restarts":0,"service":"db","state":"running","uptime_s":503860},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":45,"service":"harvester","state":"running","uptime_s":1025},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":8,"service":"lab-api","state":"running","uptime_s":18642},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.8,"restarts":8,"service":"lab-sync","state":"running","uptime_s":18693},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":323.1,"restarts":8,"service":"research","state":"running","uptime_s":18687},{"commit":"efc9857b8379","cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.1,"restarts":0,"service":"trader","state":"running","uptime_s":180076}],"cron":{"lab_ops":{"at":"2026-10-24T12:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T12:20:04+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-24T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T12:22:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T12:22:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
