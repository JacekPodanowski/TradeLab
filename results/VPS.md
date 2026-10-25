# VPS · 2026-10-25 21:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 42m · restarts 11 · CPU 0.0% · mem 81 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 7h 42m · restarts 33 · CPU 2.9% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 7d 5h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 38m · restarts 93 · CPU 20.0% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 7h 42m · restarts 11 · CPU 14.5% · mem 63 MiB of 256 MiB (24%)
- **lab-sync** running · up 7h 42m · restarts 11 · CPU 0.0% · mem 134 MiB of 256 MiB (53%)
- **research** running · up 7h 42m · restarts 11 · CPU 14.8% · mem 410 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 12.5% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.6 of 95.8 GB used

## Checkout
- main @ e7fd91b (code 47250a8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 21:57 UTC (0m ago) · HEAD last moved 10-25 21:51 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 21:57 UTC (0m ago), exit 0, 1.4 s
- lab_watchdog: last 10-25 21:55 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-25 21:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 21:57 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 744e43999e52 · Lab 744e43999e52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 21:57 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T21:58:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"47250a8","commit":"e7fd91b","head_moved":"2026-10-25T21:51:40+00:00","last_fetch":"2026-10-25T21:57:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":81.1,"restarts":11,"service":"analyzer","state":"running","uptime_s":27728},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":624758},{"commit":null,"cpu_pct":2.85,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.9,"restarts":33,"service":"dashboard","state":"running","uptime_s":27733},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.8,"restarts":0,"service":"db","state":"running","uptime_s":624758},{"commit":null,"cpu_pct":19.99,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.0,"restarts":93,"service":"harvester","state":"running","uptime_s":2304},{"commit":null,"cpu_pct":14.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.7,"restarts":11,"service":"lab-api","state":"running","uptime_s":27725},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":134.5,"restarts":11,"service":"lab-sync","state":"running","uptime_s":27775},{"commit":null,"cpu_pct":14.76,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":409.7,"restarts":11,"service":"research","state":"running","uptime_s":27759},{"commit":"efc9857b8379","cpu_pct":12.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.9,"restarts":0,"service":"trader","state":"running","uptime_s":300973}],"cron":{"lab_ops":{"at":"2026-10-25T21:57:03+00:00","exit":0,"seconds":1.4},"lab_watchdog":{"at":"2026-10-25T21:55:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-25T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T21:57:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"744e43999e52","bundle_pending":null,"lab_bundle":"744e43999e52","last_ok":"2026-10-25T21:57:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
