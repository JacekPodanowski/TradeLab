# VPS · 2026-10-30 22:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 0h · restarts 15 · CPU 0.0% · mem 208 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 0h · restarts 50 · CPU 0.3% · mem 21 MiB of 256 MiB (8%)
- **db** running (healthy) · up 12d 5h · restarts 0 · CPU 9.8% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 40m · restarts 24 · CPU 6.0% · mem 392 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2d 0h · restarts 15 · CPU 1.1% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 0h · restarts 15 · CPU 0.0% · mem 202 MiB of 320 MiB (63%)
- **research** running · up 2d 0h · restarts 15 · CPU 11.9% · mem 789 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 4d 8h · restarts 0 · CPU 63.5% · mem 202 MiB of 512 MiB (39%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 6ba660d (code 8e000b2) · behind main 0 (as of the last fetch) · 27 changed tracked file(s)
- last fetch 10-30 22:19 UTC (0m ago) · HEAD last moved 10-30 22:06 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 22:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 22:20 UTC (-1m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-30 22:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 22:19 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 22:20 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T22:20:02+00:00","checkout":{"behind":0,"branch":"main","changed":27,"code_commit":"8e000b2","commit":"6ba660d","head_moved":"2026-10-30T22:06:48+00:00","last_fetch":"2026-10-30T22:19:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":207.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":172911},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1058078},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":173087},{"commit":null,"cpu_pct":9.76,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.0,"restarts":0,"service":"db","state":"running","uptime_s":1058078},{"commit":null,"cpu_pct":6.05,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":392.2,"restarts":24,"service":"harvester","state":"running","uptime_s":2420},{"commit":null,"cpu_pct":1.1,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.7,"restarts":15,"service":"lab-api","state":"running","uptime_s":173126},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":202.5,"restarts":15,"service":"lab-sync","state":"running","uptime_s":173140},{"commit":null,"cpu_pct":11.93,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":789.1,"restarts":15,"service":"research","state":"running","uptime_s":173086},{"commit":"efc9857b8379","cpu_pct":63.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.9,"restarts":0,"service":"trader","state":"running","uptime_s":377544}],"cron":{"lab_ops":{"at":"2026-10-30T22:19:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T22:20:05+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-30T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T22:20:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T22:19:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
