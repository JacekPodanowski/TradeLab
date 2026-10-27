# VPS · 2026-10-27 15:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 24m · restarts 8 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 28m · restarts 43 · CPU 4.4% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 8d 23h · restarts 0 · CPU 1.2% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 10m · restarts 8 · CPU 5.3% · mem 442 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 1h 28m · restarts 8 · CPU 0.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 28m · restarts 8 · CPU 0.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 1h 27m · restarts 8 · CPU 0.0% · mem 737 MiB of 4096 MiB (18%)
- **trader** running (healthy) · up 1d 2h · restarts 0 · CPU 20.9% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ 199aa3d (code 647d902) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-27 15:50 UTC (0m ago) · HEAD last moved 10-27 15:41 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 15:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 15:50 UTC (1m ago), exit 0, 1.3 s
- trader_autodeploy: last 10-27 15:07 UTC (43m ago), exit 0, 6.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 15:50 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 4af29d38519a · Lab 4af29d38519a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 15:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T15:51:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"647d902","commit":"199aa3d","head_moved":"2026-10-27T15:41:26+00:00","last_fetch":"2026-10-27T15:50:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.6,"restarts":8,"service":"analyzer","state":"running","uptime_s":5087},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":775541},{"commit":null,"cpu_pct":4.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":43,"service":"dashboard","state":"running","uptime_s":5324},{"commit":null,"cpu_pct":1.25,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":775541},{"commit":null,"cpu_pct":5.26,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":442.4,"restarts":8,"service":"harvester","state":"running","uptime_s":625},{"commit":null,"cpu_pct":0.55,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":8,"service":"lab-api","state":"running","uptime_s":5319},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":120.0,"restarts":8,"service":"lab-sync","state":"running","uptime_s":5324},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":736.8,"restarts":8,"service":"research","state":"running","uptime_s":5240},{"commit":"efc9857b8379","cpu_pct":20.9,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.9,"restarts":0,"service":"trader","state":"running","uptime_s":95007}],"cron":{"lab_ops":{"at":"2026-10-27T15:50:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T15:50:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-10-27T15:07:09+00:00","exit":0,"seconds":6.4}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T15:50:48+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4af29d38519a","bundle_pending":null,"lab_bundle":"4af29d38519a","last_ok":"2026-10-27T15:50:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
