# VPS · 2026-10-20 17:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 37m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 1h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 36m · restarts 15 · CPU 0.9% · mem 114 MiB of 256 MiB (45%)
- **db** running (healthy) · up 2d 1h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 37m · restarts 0 · CPU 8.6% · mem 495 MiB of 1024 MiB (48%)
- **lab-api** running (healthy) · up 3h 37m · restarts 2 · CPU 0.6% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 3h 36m · restarts 3 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 3h 36m · restarts 3 · CPU 0.4% · mem 393 MiB of 5632 MiB (7%)
- **trader** running (healthy) · up 4h 2m · restarts 0 · CPU 1.6% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.15 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 188a64e (code 4ad3e89) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-20 17:47 UTC (0m ago) · HEAD last moved 10-20 17:36 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 17:47 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-20 17:45 UTC (3m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-20 17:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 17:47 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 17:47 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T17:48:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"4ad3e89","commit":"188a64e","head_moved":"2026-10-20T17:36:20+00:00","last_fetch":"2026-10-20T17:47:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":13038},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":177760},{"commit":null,"cpu_pct":0.92,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":114.2,"restarts":15,"service":"dashboard","state":"running","uptime_s":13016},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":177760},{"commit":null,"cpu_pct":8.62,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":494.9,"restarts":0,"service":"harvester","state":"running","uptime_s":13035},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":13036},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.1,"restarts":3,"service":"lab-sync","state":"running","uptime_s":13017},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":393.3,"restarts":3,"service":"research","state":"running","uptime_s":12991},{"commit":"a21d6984b525","cpu_pct":1.55,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.4,"restarts":0,"service":"trader","state":"running","uptime_s":14544}],"cron":{"lab_ops":{"at":"2026-10-20T17:47:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-20T17:45:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-20T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.15,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T17:47:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T17:47:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
