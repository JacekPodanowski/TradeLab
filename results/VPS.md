# VPS · 2026-10-28 03:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 14m · restarts 10 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 15m · restarts 45 · CPU 0.2% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 11h · restarts 0 · CPU 10.6% · mem 43 MiB of 128 MiB (33%)
- **harvester** running · up 17m · restarts 6 · CPU 0.0% · mem 18 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 1h 15m · restarts 10 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 16m · restarts 10 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 1h 13m · restarts 10 · CPU 104.5% · mem 535 MiB of 4096 MiB (13%)
- **trader** running (healthy) · up 1d 14h · restarts 0 · CPU 56.7% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.8 of 95.8 GB used

## Checkout
- main @ 702d729 (code b3f3a57) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 03:34 UTC (0m ago) · HEAD last moved 10-28 03:22 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 03:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 03:35 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-28 03:07 UTC (28m ago), exit 0, 3.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 03:34 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 03:33 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T03:35:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"b3f3a57","commit":"702d729","head_moved":"2026-10-28T03:22:42+00:00","last_fetch":"2026-10-28T03:34:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":10,"service":"analyzer","state":"running","uptime_s":4444},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":817780},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.4,"restarts":45,"service":"dashboard","state":"running","uptime_s":4527},{"commit":null,"cpu_pct":10.63,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.8,"restarts":0,"service":"db","state":"running","uptime_s":817780},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":18.2,"restarts":6,"service":"harvester","state":"running","uptime_s":1036},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":10,"service":"lab-api","state":"running","uptime_s":4523},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.7,"restarts":10,"service":"lab-sync","state":"running","uptime_s":4566},{"commit":null,"cpu_pct":104.5,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":535.1,"restarts":10,"service":"research","state":"running","uptime_s":4437},{"commit":"efc9857b8379","cpu_pct":56.66,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.5,"restarts":0,"service":"trader","state":"running","uptime_s":137246}],"cron":{"lab_ops":{"at":"2026-10-28T03:34:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T03:35:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-28T03:07:04+00:00","exit":0,"seconds":3.1}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T03:33:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T03:34:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
