# VPS · 2026-10-22 11:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 40m · restarts 2 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 19h · restarts 0 · CPU 3.7% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 42m · restarts 24 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 3d 19h · restarts 0 · CPU 4.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 30m · restarts 11 · CPU 11.1% · mem 373 MiB of 1024 MiB (36%)
- **lab-api** running (healthy) · up 42m · restarts 2 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 43m · restarts 2 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 42m · restarts 2 · CPU 0.0% · mem 241 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 1h 12m · restarts 0 · CPU 4.6% · mem 178 MiB of 512 MiB (35%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 68f854b (code cc50ad8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-22 11:33 UTC (0m ago) · HEAD last moved 10-22 11:22 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer cc50ad8 · dashboard cc50ad8 · lab-api cc50ad8 · lab-sync cc50ad8 · research cc50ad8 · trader efc9857 · main's code cc50ad8

## Cron
- lab_ops: last 10-22 11:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 11:30 UTC (4m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-22 11:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 11:33 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 11:32 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T11:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"cc50ad8","commit":"68f854b","head_moved":"2026-10-22T11:22:40+00:00","last_fetch":"2026-10-22T11:33:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cc50ad8","dashboard":"cc50ad8","lab-api":"cc50ad8","lab-sync":"cc50ad8","research":"cc50ad8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":2453},{"commit":null,"cpu_pct":3.71,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":328120},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":24,"service":"dashboard","state":"running","uptime_s":2568},{"commit":null,"cpu_pct":4.05,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.6,"restarts":0,"service":"db","state":"running","uptime_s":328120},{"commit":null,"cpu_pct":11.05,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":372.6,"restarts":11,"service":"harvester","state":"running","uptime_s":1844},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":2570},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":2593},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":241.4,"restarts":2,"service":"research","state":"running","uptime_s":2531},{"commit":"efc9857b8379","cpu_pct":4.61,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":177.8,"restarts":0,"service":"trader","state":"running","uptime_s":4336}],"cron":{"lab_ops":{"at":"2026-10-22T11:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T11:30:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-22T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T11:32:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T11:33:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
