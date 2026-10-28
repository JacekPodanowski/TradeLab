# VPS · 2026-10-28 04:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 47m · restarts 10 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 48m · restarts 45 · CPU 0.3% · mem 69 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 11h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 9m · restarts 7 · CPU 1.9% · mem 395 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1h 48m · restarts 10 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 49m · restarts 10 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 1h 46m · restarts 10 · CPU 0.0% · mem 542 MiB of 4096 MiB (13%)
- **trader** running (healthy) · up 1d 14h · restarts 0 · CPU 1.5% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.8 of 95.8 GB used

## Checkout
- main @ 8e8749d (code b3f3a57) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-28 04:08 UTC (-1m ago) · HEAD last moved 10-28 03:54 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 04:07 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-28 04:05 UTC (3m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-28 04:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 04:08 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 04:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T04:08:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"b3f3a57","commit":"8e8749d","head_moved":"2026-10-28T03:54:26+00:00","last_fetch":"2026-10-28T04:08:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.1,"restarts":10,"service":"analyzer","state":"running","uptime_s":6424},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":819761},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.4,"restarts":45,"service":"dashboard","state":"running","uptime_s":6507},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.4,"restarts":0,"service":"db","state":"running","uptime_s":819761},{"commit":null,"cpu_pct":1.9,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":394.9,"restarts":7,"service":"harvester","state":"running","uptime_s":551},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":10,"service":"lab-api","state":"running","uptime_s":6504},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.6,"restarts":10,"service":"lab-sync","state":"running","uptime_s":6547},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":541.6,"restarts":10,"service":"research","state":"running","uptime_s":6418},{"commit":"efc9857b8379","cpu_pct":1.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.8,"restarts":0,"service":"trader","state":"running","uptime_s":139227}],"cron":{"lab_ops":{"at":"2026-10-28T04:07:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-28T04:05:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-28T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T04:07:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T04:08:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
