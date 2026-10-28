# VPS · 2026-10-28 13:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 4m · restarts 14 · CPU 0.0% · mem 67 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 5m · restarts 49 · CPU 0.9% · mem 75 MiB of 256 MiB (29%)
- **db** running (healthy) · up 9d 21h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 2h 45m · restarts 3 · CPU 4.5% · mem 537 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 3h 5m · restarts 14 · CPU 0.8% · mem 20 MiB of 192 MiB (11%)
- **lab-sync** running · up 3h 6m · restarts 14 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 3h 5m · restarts 14 · CPU 0.0% · mem 699 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 23h · restarts 0 · CPU 6.8% · mem 202 MiB of 512 MiB (39%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.8 of 95.8 GB used

## Checkout
- main @ cb33548 (code 28893fa) · behind main 0 (as of the last fetch) · 17 changed tracked file(s)
- last fetch 10-28 13:25 UTC (0m ago) · HEAD last moved 10-28 13:12 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 13:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 13:25 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-28 13:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 13:25 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 0abc29945101 · Lab 0abc29945101 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 13:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T13:26:04+00:00","checkout":{"behind":0,"branch":"main","changed":17,"code_commit":"28893fa","commit":"cb33548","head_moved":"2026-10-28T13:12:39+00:00","last_fetch":"2026-10-28T13:25:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":67.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":11094},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":853241},{"commit":null,"cpu_pct":0.93,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.8,"restarts":49,"service":"dashboard","state":"running","uptime_s":11143},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.5,"restarts":0,"service":"db","state":"running","uptime_s":853241},{"commit":null,"cpu_pct":4.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":536.8,"restarts":3,"service":"harvester","state":"running","uptime_s":9935},{"commit":null,"cpu_pct":0.81,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":20.4,"restarts":14,"service":"lab-api","state":"running","uptime_s":11126},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.0,"restarts":14,"service":"lab-sync","state":"running","uptime_s":11174},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":698.7,"restarts":14,"service":"research","state":"running","uptime_s":11142},{"commit":"efc9857b8379","cpu_pct":6.76,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.7,"restarts":0,"service":"trader","state":"running","uptime_s":172707}],"cron":{"lab_ops":{"at":"2026-10-28T13:25:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T13:25:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-28T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T13:26:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"0abc29945101","bundle_pending":null,"lab_bundle":"0abc29945101","last_ok":"2026-10-28T13:25:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
