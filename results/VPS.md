# VPS · 2026-10-23 03:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 44m · restarts 4 · CPU 0.0% · mem 15 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 4d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 12h 48m · restarts 26 · CPU 0.3% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 4d 10h · restarts 0 · CPU 0.0% · mem 22 MiB of 128 MiB (17%)
- **harvester** running · up 40m · restarts 17 · CPU 39.8% · mem 404 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 12h 48m · restarts 4 · CPU 0.3% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 12h 49m · restarts 4 · CPU 0.1% · mem 124 MiB of 256 MiB (49%)
- **research** running · up 12h 48m · restarts 4 · CPU 164.5% · mem 608 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 16h 38m · restarts 0 · CPU 155.2% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ 8756d88 (code ed836c7) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-23 02:59 UTC (0m ago) · HEAD last moved 10-23 02:48 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 02:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 03:00 UTC (-1m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-23 02:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 02:59 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 02:59 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T03:00:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"ed836c7","commit":"8756d88","head_moved":"2026-10-23T02:48:47+00:00","last_fetch":"2026-10-23T02:59:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":15.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":45850},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":383679},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.1,"restarts":26,"service":"dashboard","state":"running","uptime_s":46116},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":21.6,"restarts":0,"service":"db","state":"running","uptime_s":383679},{"commit":null,"cpu_pct":39.81,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":403.7,"restarts":17,"service":"harvester","state":"running","uptime_s":2427},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":46115},{"commit":null,"cpu_pct":0.14,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":124.5,"restarts":4,"service":"lab-sync","state":"running","uptime_s":46147},{"commit":null,"cpu_pct":164.49,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":607.7,"restarts":4,"service":"research","state":"running","uptime_s":46106},{"commit":"efc9857b8379","cpu_pct":155.25,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.3,"restarts":0,"service":"trader","state":"running","uptime_s":59894}],"cron":{"lab_ops":{"at":"2026-10-23T02:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T03:00:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-23T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T02:59:02+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T02:59:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
