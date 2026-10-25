# VPS · 2026-10-25 06:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 4m · restarts 10 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 13h · restarts 0 · CPU 6.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 9m · restarts 32 · CPU 0.5% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 13h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 3m · restarts 71 · CPU 5.3% · mem 415 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 4h 8m · restarts 10 · CPU 0.5% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 4h 9m · restarts 10 · CPU 0.0% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 4h 8m · restarts 10 · CPU 129.3% · mem 395 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 19h · restarts 0 · CPU 1.4% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.4 of 95.8 GB used

## Checkout
- main @ a5e3692 (code 2a3e73b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 06:19 UTC (0m ago) · HEAD last moved 10-25 06:09 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 06:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 06:20 UTC (0m ago), exit 0, 8.7 s
- trader_autodeploy: last 10-25 06:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 06:19 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 06:18 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T06:20:10+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2a3e73b","commit":"a5e3692","head_moved":"2026-10-25T06:09:41+00:00","last_fetch":"2026-10-25T06:19:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":14653},{"commit":null,"cpu_pct":6.54,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":568486},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.5,"restarts":32,"service":"dashboard","state":"running","uptime_s":14941},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.3,"restarts":0,"service":"db","state":"running","uptime_s":568486},{"commit":null,"cpu_pct":5.29,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":414.7,"restarts":71,"service":"harvester","state":"running","uptime_s":214},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.5,"restarts":10,"service":"lab-api","state":"running","uptime_s":14931},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.8,"restarts":10,"service":"lab-sync","state":"running","uptime_s":14948},{"commit":null,"cpu_pct":129.31,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":395.4,"restarts":10,"service":"research","state":"running","uptime_s":14884},{"commit":"efc9857b8379","cpu_pct":1.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.1,"restarts":0,"service":"trader","state":"running","uptime_s":244702}],"cron":{"lab_ops":{"at":"2026-10-25T06:19:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T06:20:09+00:00","exit":0,"seconds":8.7},"trader_autodeploy":{"at":"2026-10-25T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T06:18:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T06:19:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
