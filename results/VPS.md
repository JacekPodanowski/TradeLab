# VPS · 2026-10-23 19:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 56m · restarts 5 · CPU 0.0% · mem 75 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 5d 2h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 4h 59m · restarts 27 · CPU 29.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 5d 2h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 1h 56m · restarts 23 · CPU 28.4% · mem 379 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 4h 59m · restarts 5 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 59m · restarts 5 · CPU 0.0% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 4h 59m · restarts 5 · CPU 1.2% · mem 244 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1d 8h · restarts 0 · CPU 6.1% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ d17e348 (code cd6072c) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-23 19:16 UTC (0m ago) · HEAD last moved 10-23 19:01 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-23 19:16 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-23 19:15 UTC (2m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-23 19:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 19:16 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 19:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T19:17:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"cd6072c","commit":"d17e348","head_moved":"2026-10-23T19:01:42+00:00","last_fetch":"2026-10-23T19:16:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.3,"restarts":5,"service":"analyzer","state":"running","uptime_s":17766},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":442302},{"commit":null,"cpu_pct":29.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":27,"service":"dashboard","state":"running","uptime_s":17972},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":442302},{"commit":null,"cpu_pct":28.42,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":379.4,"restarts":23,"service":"harvester","state":"running","uptime_s":7016},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.9,"restarts":5,"service":"lab-api","state":"running","uptime_s":17970},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.0,"restarts":5,"service":"lab-sync","state":"running","uptime_s":17976},{"commit":null,"cpu_pct":1.18,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":243.8,"restarts":5,"service":"research","state":"running","uptime_s":17966},{"commit":"efc9857b8379","cpu_pct":6.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.9,"restarts":0,"service":"trader","state":"running","uptime_s":118517}],"cron":{"lab_ops":{"at":"2026-10-23T19:16:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-23T19:15:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-23T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T19:16:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T19:16:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
