# VPS · 2026-10-24 13:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 24m · restarts 8 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 5d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 27m · restarts 30 · CPU 0.4% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 21h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 12m · restarts 47 · CPU 3.1% · mem 399 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 6h 27m · restarts 8 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 6h 28m · restarts 8 · CPU 0.0% · mem 131 MiB of 256 MiB (51%)
- **research** running · up 6h 28m · restarts 8 · CPU 102.4% · mem 530 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 2d 3h · restarts 0 · CPU 2.4% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.5 of 95.8 GB used

## Checkout
- main @ d41d49f (code 4e85b5a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 13:39 UTC (0m ago) · HEAD last moved 10-24 13:30 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 4e85b5a · dashboard 4e85b5a · lab-api 4e85b5a · lab-sync 4e85b5a · research 4e85b5a · trader efc9857 · main's code 4e85b5a

## Cron
- lab_ops: last 10-24 13:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 13:40 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-24 13:07 UTC (32m ago), exit 0, 3.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 13:39 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 13:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T13:40:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4e85b5a","commit":"d41d49f","head_moved":"2026-10-24T13:30:54+00:00","last_fetch":"2026-10-24T13:39:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4e85b5a","dashboard":"4e85b5a","lab-api":"4e85b5a","lab-sync":"4e85b5a","research":"4e85b5a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.5,"restarts":8,"service":"analyzer","state":"running","uptime_s":23052},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":508481},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.4,"restarts":30,"service":"dashboard","state":"running","uptime_s":23269},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.6,"restarts":0,"service":"db","state":"running","uptime_s":508481},{"commit":null,"cpu_pct":3.12,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":399.3,"restarts":47,"service":"harvester","state":"running","uptime_s":720},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":8,"service":"lab-api","state":"running","uptime_s":23263},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":130.6,"restarts":8,"service":"lab-sync","state":"running","uptime_s":23313},{"commit":null,"cpu_pct":102.37,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":530.5,"restarts":8,"service":"research","state":"running","uptime_s":23307},{"commit":"efc9857b8379","cpu_pct":2.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":184696}],"cron":{"lab_ops":{"at":"2026-10-24T13:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T13:40:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-24T13:07:05+00:00","exit":0,"seconds":3.2}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T13:39:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T13:39:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
