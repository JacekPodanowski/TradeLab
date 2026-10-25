# VPS · 2026-10-25 04:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 26m · restarts 10 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 30m · restarts 32 · CPU 1.4% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 6d 12h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 19m · restarts 68 · CPU 7.5% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2h 30m · restarts 10 · CPU 1.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 30m · restarts 10 · CPU 0.0% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 2h 29m · restarts 10 · CPU 0.0% · mem 348 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 18h · restarts 0 · CPU 1.6% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.3 of 95.8 GB used

## Checkout
- main @ f177ab8 (code 2a3e73b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-25 04:41 UTC (0m ago) · HEAD last moved 10-25 04:33 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 04:41 UTC (0m ago), exit 0, 2.6 s
- lab_watchdog: last 10-25 04:40 UTC (1m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-25 04:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 04:41 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 04:41 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T04:42:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2a3e73b","commit":"f177ab8","head_moved":"2026-10-25T04:33:59+00:00","last_fetch":"2026-10-25T04:41:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":8764},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":562597},{"commit":null,"cpu_pct":1.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.2,"restarts":32,"service":"dashboard","state":"running","uptime_s":9052},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.2,"restarts":0,"service":"db","state":"running","uptime_s":562597},{"commit":null,"cpu_pct":7.46,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":383.6,"restarts":68,"service":"harvester","state":"running","uptime_s":1177},{"commit":null,"cpu_pct":1.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":9042},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.6,"restarts":10,"service":"lab-sync","state":"running","uptime_s":9059},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":347.6,"restarts":10,"service":"research","state":"running","uptime_s":8995},{"commit":"efc9857b8379","cpu_pct":1.6,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.3,"restarts":0,"service":"trader","state":"running","uptime_s":238813}],"cron":{"lab_ops":{"at":"2026-10-25T04:41:04+00:00","exit":0,"seconds":2.6},"lab_watchdog":{"at":"2026-10-25T04:40:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-25T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T04:41:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T04:41:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
