# VPS · 2026-10-25 09:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 8m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 16h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 12m · restarts 32 · CPU 0.3% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 6d 16h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 23m · restarts 75 · CPU 0.0% · mem 12 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 7h 12m · restarts 10 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **lab-sync** running · up 7h 13m · restarts 10 · CPU 0.0% · mem 121 MiB of 256 MiB (47%)
- **research** running · up 7h 11m · restarts 10 · CPU 0.0% · mem 422 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 2d 23h · restarts 0 · CPU 1.0% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.4 of 95.8 GB used

## Checkout
- main @ 45b7fae (code 2a3e73b) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 09:23 UTC (0m ago) · HEAD last moved 10-25 09:18 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 09:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 09:20 UTC (4m ago), exit 0, 3.5 s
- trader_autodeploy: last 10-25 09:07 UTC (17m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 09:23 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 09:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T09:24:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2a3e73b","commit":"45b7fae","head_moved":"2026-10-25T09:18:55+00:00","last_fetch":"2026-10-25T09:23:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":77.0,"restarts":10,"service":"analyzer","state":"running","uptime_s":25688},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":579521},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.1,"restarts":32,"service":"dashboard","state":"running","uptime_s":25976},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.0,"restarts":0,"service":"db","state":"running","uptime_s":579521},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.1,"restarts":75,"service":"harvester","state":"running","uptime_s":1395},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":21.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":25966},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":121.2,"restarts":10,"service":"lab-sync","state":"running","uptime_s":25983},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":421.9,"restarts":10,"service":"research","state":"running","uptime_s":25919},{"commit":"efc9857b8379","cpu_pct":1.0,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":207.9,"restarts":0,"service":"trader","state":"running","uptime_s":255737}],"cron":{"lab_ops":{"at":"2026-10-25T09:23:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T09:20:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-10-25T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T09:23:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T09:23:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
