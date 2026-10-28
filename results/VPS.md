# VPS · 2026-10-28 03:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 41m · restarts 10 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 42m · restarts 45 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 10h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 25m · restarts 5 · CPU 0.0% · mem 13 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 42m · restarts 10 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 43m · restarts 10 · CPU 0.0% · mem 99 MiB of 256 MiB (39%)
- **research** running · up 40m · restarts 10 · CPU 268.5% · mem 1225 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 1d 13h · restarts 0 · CPU 3.2% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.9 of 95.8 GB used

## Checkout
- main @ 6cc7102 (code b3f3a57) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 03:01 UTC (0m ago) · HEAD last moved 10-28 02:50 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 03:01 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 03:00 UTC (1m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-28 02:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 03:01 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 03:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T03:02:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"b3f3a57","commit":"6cc7102","head_moved":"2026-10-28T02:50:48+00:00","last_fetch":"2026-10-28T03:01:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":10,"service":"analyzer","state":"running","uptime_s":2463},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":815800},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.6,"restarts":45,"service":"dashboard","state":"running","uptime_s":2546},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.4,"restarts":0,"service":"db","state":"running","uptime_s":815800},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.7,"restarts":5,"service":"harvester","state":"running","uptime_s":1522},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":2543},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":98.8,"restarts":10,"service":"lab-sync","state":"running","uptime_s":2585},{"commit":null,"cpu_pct":268.48,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1224.7,"restarts":10,"service":"research","state":"running","uptime_s":2457},{"commit":"efc9857b8379","cpu_pct":3.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.4,"restarts":0,"service":"trader","state":"running","uptime_s":135266}],"cron":{"lab_ops":{"at":"2026-10-28T03:01:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T03:00:05+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-28T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T03:01:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T03:01:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
