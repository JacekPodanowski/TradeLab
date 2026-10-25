# VPS · 2026-10-25 02:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16m · restarts 10 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 10h · restarts 0 · CPU 7.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20m · restarts 32 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 6d 10h · restarts 0 · CPU 1.8% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 1m · restarts 65 · CPU 40.8% · mem 409 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 20m · restarts 10 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 10 · CPU 0.0% · mem 107 MiB of 256 MiB (42%)
- **research** running · up 19m · restarts 10 · CPU 0.1% · mem 210 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 2d 16h · restarts 0 · CPU 2.1% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ b5e6812 (code 2a3e73b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-25 02:31 UTC (0m ago) · HEAD last moved 10-25 02:27 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 02:31 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 02:30 UTC (2m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-25 02:07 UTC (25m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 02:31 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 02:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T02:32:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2a3e73b","commit":"b5e6812","head_moved":"2026-10-25T02:27:07+00:00","last_fetch":"2026-10-25T02:31:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":966},{"commit":null,"cpu_pct":7.87,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":554799},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.1,"restarts":32,"service":"dashboard","state":"running","uptime_s":1254},{"commit":null,"cpu_pct":1.76,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":554799},{"commit":null,"cpu_pct":40.78,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":408.6,"restarts":65,"service":"harvester","state":"running","uptime_s":109},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":1244},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":107.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":1261},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":210.1,"restarts":10,"service":"research","state":"running","uptime_s":1197},{"commit":"efc9857b8379","cpu_pct":2.14,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.4,"restarts":0,"service":"trader","state":"running","uptime_s":231015}],"cron":{"lab_ops":{"at":"2026-10-25T02:31:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T02:30:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-25T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T02:31:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T02:31:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
