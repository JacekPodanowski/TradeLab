# VPS · 2026-10-23 10:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20h 37m · restarts 4 · CPU 0.0% · mem 163 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 4d 18h · restarts 0 · CPU 4.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20h 41m · restarts 26 · CPU 0.2% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 4d 18h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 1h 3m · restarts 20 · CPU 3.2% · mem 428 MiB of 1024 MiB (42%)
- **lab-api** running (healthy) · up 20h 41m · restarts 4 · CPU 0.4% · mem 18 MiB of 256 MiB (7%)
- **lab-sync** running · up 20h 42m · restarts 4 · CPU 0.0% · mem 129 MiB of 256 MiB (50%)
- **research** running · up 20h 41m · restarts 4 · CPU 125.2% · mem 826 MiB of 6144 MiB (13%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 6.2% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ e7bc5cf (code ed836c7) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-23 10:52 UTC (0m ago) · HEAD last moved 10-23 10:40 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 10:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 10:50 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-23 10:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 10:52 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 10:51 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T10:53:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"ed836c7","commit":"e7bc5cf","head_moved":"2026-10-23T10:40:37+00:00","last_fetch":"2026-10-23T10:52:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":162.9,"restarts":4,"service":"analyzer","state":"running","uptime_s":74229},{"commit":null,"cpu_pct":4.82,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":412058},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.7,"restarts":26,"service":"dashboard","state":"running","uptime_s":74495},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.9,"restarts":0,"service":"db","state":"running","uptime_s":412058},{"commit":null,"cpu_pct":3.19,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":428.3,"restarts":20,"service":"harvester","state":"running","uptime_s":3791},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":74494},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.9,"restarts":4,"service":"lab-sync","state":"running","uptime_s":74526},{"commit":null,"cpu_pct":125.25,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":826.3,"restarts":4,"service":"research","state":"running","uptime_s":74486},{"commit":"efc9857b8379","cpu_pct":6.21,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":88274}],"cron":{"lab_ops":{"at":"2026-10-23T10:52:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T10:50:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-23T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T10:51:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T10:52:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
