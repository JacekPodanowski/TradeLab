# VPS · 2026-10-22 15:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 22m · restarts 4 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 26m · restarts 26 · CPU 0.3% · mem 103 MiB of 256 MiB (40%)
- **db** running (healthy) · up 3d 23h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 4m · restarts 12 · CPU 7.6% · mem 398 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 1h 26m · restarts 4 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 27m · restarts 4 · CPU 0.0% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 1h 26m · restarts 4 · CPU 0.0% · mem 241 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 5h 16m · restarts 0 · CPU 42.4% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 39eb259 (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 15:37 UTC (0m ago) · HEAD last moved 10-22 15:29 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 15:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 15:35 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-22 15:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 15:37 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 15:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T15:38:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"39eb259","head_moved":"2026-10-22T15:29:48+00:00","last_fetch":"2026-10-22T15:37:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":4,"service":"analyzer","state":"running","uptime_s":4930},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":342759},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":103.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":5197},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":342759},{"commit":null,"cpu_pct":7.56,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":397.6,"restarts":12,"service":"harvester","state":"running","uptime_s":7477},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":5195},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":106.7,"restarts":4,"service":"lab-sync","state":"running","uptime_s":5227},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":241.4,"restarts":4,"service":"research","state":"running","uptime_s":5187},{"commit":"efc9857b8379","cpu_pct":42.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.2,"restarts":0,"service":"trader","state":"running","uptime_s":18975}],"cron":{"lab_ops":{"at":"2026-10-22T15:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T15:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-22T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T15:37:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T15:37:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
