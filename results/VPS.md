# VPS · 2026-10-27 10:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5m · restarts 5 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 18h · restarts 0 · CPU 8.9% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9m · restarts 40 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 18h · restarts 0 · CPU 3.0% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 39m · restarts 144 · CPU 5.8% · mem 399 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 9m · restarts 5 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 5 · CPU 0.0% · mem 91 MiB of 256 MiB (36%)
- **research** running · up 9m · restarts 5 · CPU 0.0% · mem 222 MiB of 4096 MiB (5%)
- **trader** running (healthy) · up 21h 29m · restarts 0 · CPU 13.5% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 6d45655 (code a33accc) · behind main 2 (as of the last fetch) · 19 changed tracked file(s)
- last fetch 10-27 10:56 UTC (0m ago) · HEAD last moved 10-27 10:47 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer a33accc · dashboard a33accc · lab-api a33accc · lab-sync a33accc · research a33accc · trader efc9857 · main's code a33accc

## Cron
- lab_ops: last 10-27 10:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 10:55 UTC (1m ago), exit 0, 2.7 s
- trader_autodeploy: last 10-27 10:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 10:56 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 10:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T10:57:03+00:00","checkout":{"behind":2,"branch":"main","changed":19,"code_commit":"a33accc","commit":"6d45655","head_moved":"2026-10-27T10:47:15+00:00","last_fetch":"2026-10-27T10:56:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"a33accc","dashboard":"a33accc","lab-api":"a33accc","lab-sync":"a33accc","research":"a33accc","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":5,"service":"analyzer","state":"running","uptime_s":358},{"commit":null,"cpu_pct":8.94,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":757900},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":40,"service":"dashboard","state":"running","uptime_s":566},{"commit":null,"cpu_pct":2.96,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.5,"restarts":0,"service":"db","state":"running","uptime_s":757900},{"commit":null,"cpu_pct":5.76,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":398.7,"restarts":144,"service":"harvester","state":"running","uptime_s":2379},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.4,"restarts":5,"service":"lab-api","state":"running","uptime_s":566},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":91.3,"restarts":5,"service":"lab-sync","state":"running","uptime_s":604},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":221.8,"restarts":5,"service":"research","state":"running","uptime_s":553},{"commit":"efc9857b8379","cpu_pct":13.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.0,"restarts":0,"service":"trader","state":"running","uptime_s":77366}],"cron":{"lab_ops":{"at":"2026-10-27T10:56:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T10:55:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-10-27T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T10:56:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T10:56:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
