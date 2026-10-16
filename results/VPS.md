# VPS · 2026-10-16 15:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 48m · restarts 3 · CPU 0.0% · mem 48 MiB of 1536 MiB (3%)
- **autoheal** running (healthy) · up 5d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **db** running (healthy) · up 4d 19h · restarts 0 · CPU 0.0% · mem 32 MiB of 320 MiB (10%)
- **harvester** running · up 44m · restarts 3 · CPU 13.6% · mem 402 MiB of 1024 MiB (39%)
- **lab-api** running (healthy) · up 2h 50m · restarts 3 · CPU 0.6% · mem 65 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 50m · restarts 3 · CPU 0.1% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 2h 48m · restarts 3 · CPU 0.0% · mem 598 MiB of 4608 MiB (13%)
- **trader** running (healthy) · up 3h 22m · restarts 0 · CPU 0.5% · mem 165 MiB of 256 MiB (64%)

## Disk
- data/: 5.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ fec8104 (code 2dfbc32) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-16 15:00 UTC (0m ago) · HEAD last moved 10-16 14:48 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 2dfbc32 · dashboard 7d3ab9f · lab-api 2dfbc32 · lab-sync 2dfbc32 · research 2dfbc32 · trader a21d698 · main's code 2dfbc32

## Cron
- lab_ops: last 10-16 15:00 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-16 15:00 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-16 14:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-16 15:00 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader e38b8de741f7 · Lab e38b8de741f7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-16 15:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-16T15:01:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2dfbc32","commit":"fec8104","head_moved":"2026-10-16T14:48:56+00:00","last_fetch":"2026-10-16T15:00:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2dfbc32","dashboard":"7d3ab9f","lab-api":"2dfbc32","lab-sync":"2dfbc32","research":"2dfbc32","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1536,"mem_mib":47.5,"restarts":3,"service":"analyzer","state":"running","uptime_s":10133},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":502990},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":32.2,"restarts":0,"service":"db","state":"running","uptime_s":416977},{"commit":null,"cpu_pct":13.58,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":401.9,"restarts":3,"service":"harvester","state":"running","uptime_s":2669},{"commit":null,"cpu_pct":0.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.1,"restarts":3,"service":"lab-api","state":"running","uptime_s":10202},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":99.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":10205},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":598.3,"restarts":3,"service":"research","state":"running","uptime_s":10137},{"commit":"a21d6984b525","cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":165.0,"restarts":0,"service":"trader","state":"running","uptime_s":12135}],"cron":{"lab_ops":{"at":"2026-10-16T15:00:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-16T15:00:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-16T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-16T15:00:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e38b8de741f7","bundle_pending":null,"lab_bundle":"e38b8de741f7","last_ok":"2026-10-16T15:00:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
