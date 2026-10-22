# VPS · 2026-10-22 17:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 34m · restarts 4 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 4d 1h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 38m · restarts 26 · CPU 0.5% · mem 103 MiB of 256 MiB (40%)
- **db** running (healthy) · up 4d 1h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 1h 46m · restarts 13 · CPU 17.6% · mem 420 MiB of 1024 MiB (41%)
- **lab-api** running (healthy) · up 3h 38m · restarts 4 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 39m · restarts 4 · CPU 0.0% · mem 109 MiB of 256 MiB (42%)
- **research** running · up 3h 38m · restarts 4 · CPU 0.1% · mem 275 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 7h 28m · restarts 0 · CPU 5.9% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 5563823 (code ed836c7) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-22 17:49 UTC (0m ago) · HEAD last moved 10-22 17:35 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 17:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 17:50 UTC (0m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-22 17:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 17:49 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 17:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T17:50:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"ed836c7","commit":"5563823","head_moved":"2026-10-22T17:35:41+00:00","last_fetch":"2026-10-22T17:49:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":75.8,"restarts":4,"service":"analyzer","state":"running","uptime_s":12852},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":350681},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":103.0,"restarts":26,"service":"dashboard","state":"running","uptime_s":13118},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.2,"restarts":0,"service":"db","state":"running","uptime_s":350681},{"commit":null,"cpu_pct":17.6,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":419.6,"restarts":13,"service":"harvester","state":"running","uptime_s":6394},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.0,"restarts":4,"service":"lab-api","state":"running","uptime_s":13117},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":13149},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":274.6,"restarts":4,"service":"research","state":"running","uptime_s":13108},{"commit":"efc9857b8379","cpu_pct":5.89,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.3,"restarts":0,"service":"trader","state":"running","uptime_s":26896}],"cron":{"lab_ops":{"at":"2026-10-22T17:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T17:50:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-22T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T17:49:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T17:49:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
