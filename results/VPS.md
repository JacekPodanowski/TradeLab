# VPS · 2026-10-28 05:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 14m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 15m · restarts 45 · CPU 83.5% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 13h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 35m · restarts 9 · CPU 7.0% · mem 486 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 3h 15m · restarts 10 · CPU 1.1% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 3h 16m · restarts 10 · CPU 0.0% · mem 130 MiB of 256 MiB (51%)
- **research** running · up 3h 13m · restarts 10 · CPU 0.0% · mem 552 MiB of 4096 MiB (13%)
- **trader** running (healthy) · up 1d 16h · restarts 0 · CPU 51.9% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.9 of 95.8 GB used

## Checkout
- main @ ced860a (code b3f3a57) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-28 05:34 UTC (0m ago) · HEAD last moved 10-28 05:29 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 05:34 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-28 05:35 UTC (0m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-28 05:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 05:34 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 05:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T05:35:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"b3f3a57","commit":"ced860a","head_moved":"2026-10-28T05:29:21+00:00","last_fetch":"2026-10-28T05:34:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":11645},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":824981},{"commit":null,"cpu_pct":83.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.6,"restarts":45,"service":"dashboard","state":"running","uptime_s":11727},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.3,"restarts":0,"service":"db","state":"running","uptime_s":824981},{"commit":null,"cpu_pct":7.04,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":485.8,"restarts":9,"service":"harvester","state":"running","uptime_s":2102},{"commit":null,"cpu_pct":1.13,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":11724},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":130.4,"restarts":10,"service":"lab-sync","state":"running","uptime_s":11767},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":552.2,"restarts":10,"service":"research","state":"running","uptime_s":11638},{"commit":"efc9857b8379","cpu_pct":51.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.9,"restarts":0,"service":"trader","state":"running","uptime_s":144447}],"cron":{"lab_ops":{"at":"2026-10-28T05:34:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-28T05:35:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-28T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T05:34:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T05:34:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
