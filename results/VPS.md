# VPS · 2026-10-25 11:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 46m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 18h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 8h 50m · restarts 32 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **db** running (healthy) · up 6d 18h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 38m · restarts 77 · CPU 2.8% · mem 382 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 8h 50m · restarts 10 · CPU 0.3% · mem 19 MiB of 256 MiB (7%)
- **lab-sync** running · up 8h 51m · restarts 10 · CPU 60.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 8h 49m · restarts 10 · CPU 0.0% · mem 425 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 3d 0h · restarts 0 · CPU 2.1% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ 69ed918 (code 2a3e73b) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 11:02 UTC (-1m ago) · HEAD last moved 10-25 10:53 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 11:01 UTC (0m ago), exit 0, 2.1 s
- lab_watchdog: last 10-25 11:00 UTC (1m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-25 10:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 11:02 UTC (-1m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 11:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T11:02:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"2a3e73b","commit":"69ed918","head_moved":"2026-10-25T10:53:37+00:00","last_fetch":"2026-10-25T11:02:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":77.0,"restarts":10,"service":"analyzer","state":"running","uptime_s":31565},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":585398},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.6,"restarts":32,"service":"dashboard","state":"running","uptime_s":31853},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.8,"restarts":0,"service":"db","state":"running","uptime_s":585398},{"commit":null,"cpu_pct":2.83,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":382.5,"restarts":77,"service":"harvester","state":"running","uptime_s":2287},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":31843},{"commit":null,"cpu_pct":60.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":124.8,"restarts":10,"service":"lab-sync","state":"running","uptime_s":31860},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":424.8,"restarts":10,"service":"research","state":"running","uptime_s":31796},{"commit":"efc9857b8379","cpu_pct":2.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.9,"restarts":0,"service":"trader","state":"running","uptime_s":261614}],"cron":{"lab_ops":{"at":"2026-10-25T11:01:03+00:00","exit":0,"seconds":2.1},"lab_watchdog":{"at":"2026-10-25T11:00:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-25T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T11:01:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T11:02:04+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
