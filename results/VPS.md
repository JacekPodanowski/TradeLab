# VPS · 2026-10-25 03:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 20m · restarts 10 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 11h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 24m · restarts 32 · CPU 0.2% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 6d 11h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 24m · restarts 66 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 1h 24m · restarts 10 · CPU 1.0% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 1h 25m · restarts 10 · CPU 110.2% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 1h 23m · restarts 10 · CPU 108.8% · mem 333 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 17h · restarts 0 · CPU 1.4% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.3 of 95.8 GB used

## Checkout
- main @ 08ffa8d (code 2a3e73b) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 03:35 UTC (1m ago) · HEAD last moved 10-25 03:30 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 03:35 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 03:35 UTC (1m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-25 03:07 UTC (28m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 03:36 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 03:34 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T03:36:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2a3e73b","commit":"08ffa8d","head_moved":"2026-10-25T03:30:51+00:00","last_fetch":"2026-10-25T03:35:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":4808},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":558641},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.2,"restarts":32,"service":"dashboard","state":"running","uptime_s":5096},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.8,"restarts":0,"service":"db","state":"running","uptime_s":558641},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":66,"service":"harvester","state":"running","uptime_s":1486},{"commit":null,"cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":5086},{"commit":null,"cpu_pct":110.18,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.5,"restarts":10,"service":"lab-sync","state":"running","uptime_s":5102},{"commit":null,"cpu_pct":108.8,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":333.0,"restarts":10,"service":"research","state":"running","uptime_s":5038},{"commit":"efc9857b8379","cpu_pct":1.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.2,"restarts":0,"service":"trader","state":"running","uptime_s":234857}],"cron":{"lab_ops":{"at":"2026-10-25T03:35:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T03:35:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-25T03:07:08+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T03:34:18+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T03:36:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
