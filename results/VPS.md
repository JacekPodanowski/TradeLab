# VPS · 2026-10-25 03:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 42m · restarts 10 · CPU 0.0% · mem 75 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 11h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 46m · restarts 32 · CPU 0.8% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 6d 11h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 5m · restarts 67 · CPU 10.2% · mem 391 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1h 46m · restarts 10 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 47m · restarts 10 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 1h 45m · restarts 10 · CPU 0.0% · mem 344 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 17h · restarts 0 · CPU 0.7% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.3 of 95.8 GB used

## Checkout
- main @ d04c6b1 (code 2a3e73b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 03:57 UTC (0m ago) · HEAD last moved 10-25 03:46 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 03:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 03:55 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-25 03:07 UTC (50m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 03:57 UTC (1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 03:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T03:58:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2a3e73b","commit":"d04c6b1","head_moved":"2026-10-25T03:46:37+00:00","last_fetch":"2026-10-25T03:57:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.6,"restarts":10,"service":"analyzer","state":"running","uptime_s":6126},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":559960},{"commit":null,"cpu_pct":0.75,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.2,"restarts":32,"service":"dashboard","state":"running","uptime_s":6414},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.4,"restarts":0,"service":"db","state":"running","uptime_s":559960},{"commit":null,"cpu_pct":10.19,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":391.2,"restarts":67,"service":"harvester","state":"running","uptime_s":342},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":6404},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":6421},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":343.7,"restarts":10,"service":"research","state":"running","uptime_s":6357},{"commit":"efc9857b8379","cpu_pct":0.68,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.2,"restarts":0,"service":"trader","state":"running","uptime_s":236175}],"cron":{"lab_ops":{"at":"2026-10-25T03:57:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T03:55:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-25T03:07:08+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T03:57:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T03:57:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
