# VPS · 2026-10-28 03:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 25m · restarts 10 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 26m · restarts 45 · CPU 10.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 11h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 28m · restarts 6 · CPU 8.0% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 26m · restarts 10 · CPU 133.4% · mem 75 MiB of 192 MiB (39%)
- **lab-sync** running · up 1h 27m · restarts 10 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 1h 24m · restarts 10 · CPU 0.0% · mem 549 MiB of 4096 MiB (13%)
- **trader** running (healthy) · up 1d 14h · restarts 0 · CPU 15.6% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.8 of 95.8 GB used

## Checkout
- main @ 0d95991 (code b3f3a57) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 03:45 UTC (0m ago) · HEAD last moved 10-28 03:38 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 03:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 03:45 UTC (1m ago), exit 0, 3.2 s
- trader_autodeploy: last 10-28 03:07 UTC (39m ago), exit 0, 3.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 03:45 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 03:44 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T03:46:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"b3f3a57","commit":"0d95991","head_moved":"2026-10-28T03:38:36+00:00","last_fetch":"2026-10-28T03:45:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.1,"restarts":10,"service":"analyzer","state":"running","uptime_s":5106},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":818442},{"commit":null,"cpu_pct":10.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.4,"restarts":45,"service":"dashboard","state":"running","uptime_s":5188},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.4,"restarts":0,"service":"db","state":"running","uptime_s":818442},{"commit":null,"cpu_pct":7.99,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":383.9,"restarts":6,"service":"harvester","state":"running","uptime_s":1698},{"commit":null,"cpu_pct":133.43,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":74.7,"restarts":10,"service":"lab-api","state":"running","uptime_s":5185},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.9,"restarts":10,"service":"lab-sync","state":"running","uptime_s":5228},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":549.4,"restarts":10,"service":"research","state":"running","uptime_s":5099},{"commit":"efc9857b8379","cpu_pct":15.6,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.3,"restarts":0,"service":"trader","state":"running","uptime_s":137908}],"cron":{"lab_ops":{"at":"2026-10-28T03:45:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T03:45:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-10-28T03:07:04+00:00","exit":0,"seconds":3.1}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T03:44:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T03:45:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
