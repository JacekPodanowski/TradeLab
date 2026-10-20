# VPS · 2026-10-20 13:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9m · restarts 0 · CPU 0.0% · mem 50 MiB of 1984 MiB (3%)
- **autoheal** running (healthy) · up 1d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1m · restarts 13 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 1d 21h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 9m · restarts 0 · CPU 0.0% · mem 18 MiB of 1024 MiB (2%)
- **lab-api** running (healthy) · up 0m · restarts 1 · CPU 0.2% · mem 59 MiB of 256 MiB (23%)
- **lab-sync** running · up 0m · restarts 1 · CPU 0.0% · mem 75 MiB of 256 MiB (29%)
- **research** running · up 0m · restarts 1 · CPU 103.9% · mem 507 MiB of 5632 MiB (9%)
- **trader** running (healthy) · up 9m · restarts 0 · CPU 1.2% · mem 86 MiB of 512 MiB (17%)

## Disk
- data/: 6.13 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.8 of 95.8 GB used

## Checkout
- main @ 5bb3f98 (code be59162) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-20 13:54 UTC (0m ago) · HEAD last moved 10-20 13:54 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer cd74bd8 · dashboard be59162 · lab-api be59162 · lab-sync be59162 · research be59162 · trader a21d698 · main's code be59162

## Cron
- lab_ops: last 10-20 13:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-20 13:55 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-20 13:07 UTC (47m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 13:54 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 093f7e116ac4 · Lab 093f7e116ac4 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 13:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T13:55:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"be59162","commit":"5bb3f98","head_moved":"2026-10-20T13:54:13+00:00","last_fetch":"2026-10-20T13:54:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd74bd8","dashboard":"be59162","lab-api":"be59162","lab-sync":"be59162","research":"be59162","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":49.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":564},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":163779},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":13,"service":"dashboard","state":"running","uptime_s":60},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.1,"restarts":0,"service":"db","state":"running","uptime_s":163779},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":17.7,"restarts":0,"service":"harvester","state":"running","uptime_s":564},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":58.9,"restarts":1,"service":"lab-api","state":"running","uptime_s":19},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":75.1,"restarts":1,"service":"lab-sync","state":"running","uptime_s":56},{"commit":null,"cpu_pct":103.9,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":507.4,"restarts":1,"service":"research","state":"running","uptime_s":33},{"commit":"a21d6984b525","cpu_pct":1.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":85.9,"restarts":0,"service":"trader","state":"running","uptime_s":564}],"cron":{"lab_ops":{"at":"2026-10-20T13:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-20T13:55:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-20T13:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.13,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T13:54:30+00:00"},"trader":{"broker_connected":true,"bundle_applied":"093f7e116ac4","bundle_pending":null,"lab_bundle":"093f7e116ac4","last_ok":"2026-10-20T13:54:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
