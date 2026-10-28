# VPS · 2026-10-28 02:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19m · restarts 10 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20m · restarts 45 · CPU 1.4% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 10h · restarts 0 · CPU 19.1% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 3m · restarts 5 · CPU 51.0% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 20m · restarts 10 · CPU 3.9% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 21m · restarts 10 · CPU 0.0% · mem 98 MiB of 256 MiB (38%)
- **research** running · up 18m · restarts 10 · CPU 0.1% · mem 1107 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 1d 13h · restarts 0 · CPU 49.4% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.8 of 95.8 GB used

## Checkout
- main @ 2b22782 (code b3f3a57) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 02:39 UTC (0m ago) · HEAD last moved 10-28 02:34 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 02:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 02:40 UTC (0m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-28 02:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 02:39 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 02:40 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T02:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"b3f3a57","commit":"2b22782","head_moved":"2026-10-28T02:34:56+00:00","last_fetch":"2026-10-28T02:39:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":10,"service":"analyzer","state":"running","uptime_s":1143},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":814479},{"commit":null,"cpu_pct":1.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.6,"restarts":45,"service":"dashboard","state":"running","uptime_s":1226},{"commit":null,"cpu_pct":19.11,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.4,"restarts":0,"service":"db","state":"running","uptime_s":814479},{"commit":null,"cpu_pct":51.01,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.3,"restarts":5,"service":"harvester","state":"running","uptime_s":202},{"commit":null,"cpu_pct":3.85,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":1222},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.3,"restarts":10,"service":"lab-sync","state":"running","uptime_s":1265},{"commit":null,"cpu_pct":0.15,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1106.9,"restarts":10,"service":"research","state":"running","uptime_s":1136},{"commit":"efc9857b8379","cpu_pct":49.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.6,"restarts":0,"service":"trader","state":"running","uptime_s":133945}],"cron":{"lab_ops":{"at":"2026-10-28T02:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T02:40:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-28T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T02:40:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T02:39:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
