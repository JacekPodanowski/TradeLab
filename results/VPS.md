# VPS · 2026-10-21 04:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 45m · restarts 3 · CPU 0.0% · mem 70 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 2d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 48m · restarts 16 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 2d 11h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 5h 48m · restarts 0 · CPU 40.4% · mem 496 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 1h 48m · restarts 3 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 49m · restarts 4 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 1h 47m · restarts 4 · CPU 0.0% · mem 315 MiB of 5632 MiB (6%)
- **trader** running (healthy) · up 14h 25m · restarts 0 · CPU 0.4% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.24 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.5 of 95.8 GB used

## Checkout
- main @ a904d85 (code d1b79a5) · behind main 1 (as of the last fetch) · 9 changed tracked file(s)
- last fetch 10-21 04:10 UTC (0m ago) · HEAD last moved 10-21 03:56 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer d1b79a5 · dashboard d1b79a5 · lab-api d1b79a5 · lab-sync d1b79a5 · research d1b79a5 · trader a21d698 · main's code d1b79a5

## Cron
- lab_ops: last 10-21 04:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-21 04:10 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-21 04:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-21 04:10 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader f6adee85890a · Lab f6adee85890a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-21 04:10 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-21T04:11:02+00:00","checkout":{"behind":1,"branch":"main","changed":9,"code_commit":"d1b79a5","commit":"a904d85","head_moved":"2026-10-21T03:56:13+00:00","last_fetch":"2026-10-21T04:10:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d1b79a5","dashboard":"d1b79a5","lab-api":"d1b79a5","lab-sync":"d1b79a5","research":"d1b79a5","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":70.4,"restarts":3,"service":"analyzer","state":"running","uptime_s":6312},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":215139},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.0,"restarts":16,"service":"dashboard","state":"running","uptime_s":6507},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":215139},{"commit":null,"cpu_pct":40.41,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":496.5,"restarts":0,"service":"harvester","state":"running","uptime_s":20930},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":6524},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.8,"restarts":4,"service":"lab-sync","state":"running","uptime_s":6564},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":315.3,"restarts":4,"service":"research","state":"running","uptime_s":6462},{"commit":"a21d6984b525","cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.8,"restarts":0,"service":"trader","state":"running","uptime_s":51923}],"cron":{"lab_ops":{"at":"2026-10-21T04:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-21T04:10:01+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-21T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.24,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-21T04:10:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f6adee85890a","bundle_pending":null,"lab_bundle":"f6adee85890a","last_ok":"2026-10-21T04:10:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
