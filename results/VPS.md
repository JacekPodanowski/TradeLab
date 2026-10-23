# VPS · 2026-10-23 01:21 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 5m · restarts 4 · CPU 0.0% · mem 15 MiB of 3008 MiB (0%)
- **autoheal** running (healthy) · up 4d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 11h 9m · restarts 26 · CPU 0.3% · mem 14 MiB of 256 MiB (6%)
- **db** running (healthy) · up 4d 8h · restarts 0 · CPU 0.0% · mem 9 MiB of 128 MiB (7%)
- **harvester** running · up 1h 47m · restarts 16 · CPU 1.4% · mem 396 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 11h 9m · restarts 4 · CPU 0.2% · mem 15 MiB of 256 MiB (6%)
- **lab-sync** running · up 11h 10m · restarts 4 · CPU 0.0% · mem 96 MiB of 256 MiB (38%)
- **research** running · up 11h 9m · restarts 4 · CPU 409.6% · mem 3495 MiB of 6144 MiB (57%)
- **trader** running (healthy) · up 14h 59m · restarts 0 · CPU 1.6% · mem 186 MiB of 512 MiB (36%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.3 of 95.8 GB used

## Checkout
- main @ b298f1f (code ed836c7) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-23 01:20 UTC (0m ago) · HEAD last moved 10-23 01:13 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 01:20 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 01:20 UTC (0m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-23 01:07 UTC (14m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 01:20 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 45 task(s), about 0.0 h · status 10-23 01:21 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T01:21:01+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"ed836c7","commit":"b298f1f","head_moved":"2026-10-23T01:13:53+00:00","last_fetch":"2026-10-23T01:20:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":14.7,"restarts":4,"service":"analyzer","state":"running","uptime_s":39909},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":377738},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.5,"restarts":26,"service":"dashboard","state":"running","uptime_s":40176},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":8.8,"restarts":0,"service":"db","state":"running","uptime_s":377738},{"commit":null,"cpu_pct":1.41,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":396.4,"restarts":16,"service":"harvester","state":"running","uptime_s":6434},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.3,"restarts":4,"service":"lab-api","state":"running","uptime_s":40174},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":96.4,"restarts":4,"service":"lab-sync","state":"running","uptime_s":40206},{"commit":null,"cpu_pct":409.64,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":3494.9,"restarts":4,"service":"research","state":"running","uptime_s":40166},{"commit":"efc9857b8379","cpu_pct":1.6,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":185.7,"restarts":0,"service":"trader","state":"running","uptime_s":53954}],"cron":{"lab_ops":{"at":"2026-10-23T01:20:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T01:20:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-23T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.3},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":45,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T01:21:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T01:20:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
