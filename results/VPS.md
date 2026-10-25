# VPS · 2026-10-25 03:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 49m · restarts 10 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 53m · restarts 32 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 6d 10h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 34m · restarts 65 · CPU 5.9% · mem 385 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 53m · restarts 10 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 54m · restarts 10 · CPU 0.0% · mem 111 MiB of 256 MiB (43%)
- **research** running · up 52m · restarts 10 · CPU 331.0% · mem 885 MiB of 6144 MiB (14%)
- **trader** running (healthy) · up 2d 16h · restarts 0 · CPU 1.0% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.8 of 95.8 GB used

## Checkout
- main @ 6df7560 (code 2a3e73b) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 03:04 UTC (0m ago) · HEAD last moved 10-25 02:58 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 03:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 03:05 UTC (-1m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-25 02:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 03:04 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 03:03 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T03:05:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2a3e73b","commit":"6df7560","head_moved":"2026-10-25T02:58:52+00:00","last_fetch":"2026-10-25T03:04:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":2947},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":556780},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":32,"service":"dashboard","state":"running","uptime_s":3235},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":556780},{"commit":null,"cpu_pct":5.93,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":385.0,"restarts":65,"service":"harvester","state":"running","uptime_s":2090},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":3225},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":111.3,"restarts":10,"service":"lab-sync","state":"running","uptime_s":3241},{"commit":null,"cpu_pct":331.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":884.9,"restarts":10,"service":"research","state":"running","uptime_s":3177},{"commit":"efc9857b8379","cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.4,"restarts":0,"service":"trader","state":"running","uptime_s":232996}],"cron":{"lab_ops":{"at":"2026-10-25T03:04:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T03:05:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-25T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T03:03:13+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T03:04:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
