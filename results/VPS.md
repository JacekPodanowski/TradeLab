# VPS · 2026-10-25 05:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 48m · restarts 10 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 52m · restarts 32 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 6d 12h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 10m · restarts 69 · CPU 5.9% · mem 407 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 2h 52m · restarts 10 · CPU 101.9% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 53m · restarts 10 · CPU 0.1% · mem 115 MiB of 256 MiB (45%)
- **research** running · up 2h 51m · restarts 10 · CPU 0.0% · mem 353 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 18h · restarts 0 · CPU 0.4% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.3 of 95.8 GB used

## Checkout
- main @ 78e9277 (code 2a3e73b) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-25 05:03 UTC (0m ago) · HEAD last moved 10-25 04:49 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 05:03 UTC (0m ago), exit 0, 2.2 s
- lab_watchdog: last 10-25 05:00 UTC (3m ago), exit 0, 3.5 s
- trader_autodeploy: last 10-25 04:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 05:03 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 05:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T05:04:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"2a3e73b","commit":"78e9277","head_moved":"2026-10-25T04:49:55+00:00","last_fetch":"2026-10-25T05:03:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":10085},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":563918},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.2,"restarts":32,"service":"dashboard","state":"running","uptime_s":10373},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.2,"restarts":0,"service":"db","state":"running","uptime_s":563918},{"commit":null,"cpu_pct":5.91,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":407.1,"restarts":69,"service":"harvester","state":"running","uptime_s":634},{"commit":null,"cpu_pct":101.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":10363},{"commit":null,"cpu_pct":0.08,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":115.0,"restarts":10,"service":"lab-sync","state":"running","uptime_s":10380},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":352.8,"restarts":10,"service":"research","state":"running","uptime_s":10316},{"commit":"efc9857b8379","cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.3,"restarts":0,"service":"trader","state":"running","uptime_s":240134}],"cron":{"lab_ops":{"at":"2026-10-25T05:03:03+00:00","exit":0,"seconds":2.2},"lab_watchdog":{"at":"2026-10-25T05:00:06+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-10-25T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T05:03:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T05:03:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
