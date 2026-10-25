# VPS · 2026-10-25 09:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 30m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 17h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 34m · restarts 32 · CPU 0.4% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 6d 17h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 3m · restarts 76 · CPU 3.1% · mem 398 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 7h 34m · restarts 10 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **lab-sync** running · up 7h 35m · restarts 10 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 7h 33m · restarts 10 · CPU 0.0% · mem 424 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 2d 23h · restarts 0 · CPU 0.5% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.4 of 95.8 GB used

## Checkout
- main @ 7ebc058 (code 2a3e73b) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-25 09:45 UTC (0m ago) · HEAD last moved 10-25 09:34 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 09:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 09:45 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-25 09:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 09:45 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 09:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T09:46:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"2a3e73b","commit":"7ebc058","head_moved":"2026-10-25T09:34:43+00:00","last_fetch":"2026-10-25T09:45:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.9,"restarts":10,"service":"analyzer","state":"running","uptime_s":27007},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":580840},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.1,"restarts":32,"service":"dashboard","state":"running","uptime_s":27295},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.0,"restarts":0,"service":"db","state":"running","uptime_s":580840},{"commit":null,"cpu_pct":3.12,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":397.6,"restarts":76,"service":"harvester","state":"running","uptime_s":192},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":21.1,"restarts":10,"service":"lab-api","state":"running","uptime_s":27285},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.3,"restarts":10,"service":"lab-sync","state":"running","uptime_s":27302},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":424.1,"restarts":10,"service":"research","state":"running","uptime_s":27238},{"commit":"efc9857b8379","cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.0,"restarts":0,"service":"trader","state":"running","uptime_s":257056}],"cron":{"lab_ops":{"at":"2026-10-25T09:45:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T09:45:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-25T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T09:45:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T09:45:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
