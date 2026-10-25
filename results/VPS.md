# VPS · 2026-10-25 08:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 51m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 15h · restarts 0 · CPU 3.8% · mem 4 MiB of 64 MiB (7%)
- **dashboard** running (healthy) · up 5h 55m · restarts 32 · CPU 0.7% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 6d 15h · restarts 0 · CPU 6.2% · mem 22 MiB of 128 MiB (18%)
- **harvester** running · up 28m · restarts 73 · CPU 2.6% · mem 485 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 5h 55m · restarts 10 · CPU 0.2% · mem 19 MiB of 256 MiB (7%)
- **lab-sync** running · up 5h 56m · restarts 10 · CPU 103.4% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 5h 54m · restarts 10 · CPU 0.5% · mem 2295 MiB of 6144 MiB (37%)
- **trader** running (healthy) · up 2d 21h · restarts 0 · CPU 2.0% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.4 of 95.8 GB used

## Checkout
- main @ 7eea3f2 (code 2a3e73b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-25 08:07 UTC (0m ago) · HEAD last moved 10-25 07:59 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 08:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 08:05 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-25 07:07 UTC (1h 0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 08:06 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 08:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T08:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2a3e73b","commit":"7eea3f2","head_moved":"2026-10-25T07:59:51+00:00","last_fetch":"2026-10-25T08:07:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":77.0,"restarts":10,"service":"analyzer","state":"running","uptime_s":21065},{"commit":null,"cpu_pct":3.84,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":4.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":574899},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.9,"restarts":32,"service":"dashboard","state":"running","uptime_s":21353},{"commit":null,"cpu_pct":6.15,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":22.4,"restarts":0,"service":"db","state":"running","uptime_s":574899},{"commit":null,"cpu_pct":2.58,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":484.7,"restarts":73,"service":"harvester","state":"running","uptime_s":1699},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.1,"restarts":10,"service":"lab-api","state":"running","uptime_s":21344},{"commit":null,"cpu_pct":103.38,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":119.9,"restarts":10,"service":"lab-sync","state":"running","uptime_s":21360},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":2294.8,"restarts":10,"service":"research","state":"running","uptime_s":21296},{"commit":"efc9857b8379","cpu_pct":1.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.5,"restarts":0,"service":"trader","state":"running","uptime_s":251115}],"cron":{"lab_ops":{"at":"2026-10-25T08:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T08:05:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-25T07:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T08:07:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T08:06:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
