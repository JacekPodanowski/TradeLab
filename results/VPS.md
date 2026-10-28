# VPS · 2026-10-28 07:14 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 53m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 54m · restarts 45 · CPU 0.5% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 14h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 10m · restarts 12 · CPU 2.2% · mem 376 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 4h 54m · restarts 10 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 4h 55m · restarts 10 · CPU 0.0% · mem 127 MiB of 256 MiB (50%)
- **research** running · up 4h 52m · restarts 10 · CPU 0.0% · mem 563 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 1d 17h · restarts 0 · CPU 2.3% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.9 of 95.8 GB used

## Checkout
- main @ 161015b (code b3f3a57) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-28 07:13 UTC (0m ago) · HEAD last moved 10-28 07:03 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 07:13 UTC (0m ago), exit 0, 1.4 s
- lab_watchdog: last 10-28 07:10 UTC (3m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-28 07:07 UTC (7m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 07:13 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 07:13 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T07:14:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"b3f3a57","commit":"161015b","head_moved":"2026-10-28T07:03:47+00:00","last_fetch":"2026-10-28T07:13:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":17581},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":830917},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":45,"service":"dashboard","state":"running","uptime_s":17664},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.3,"restarts":0,"service":"db","state":"running","uptime_s":830917},{"commit":null,"cpu_pct":2.2,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":375.9,"restarts":12,"service":"harvester","state":"running","uptime_s":644},{"commit":null,"cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":17660},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":127.1,"restarts":10,"service":"lab-sync","state":"running","uptime_s":17703},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":563.1,"restarts":10,"service":"research","state":"running","uptime_s":17574},{"commit":"efc9857b8379","cpu_pct":2.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":207.3,"restarts":0,"service":"trader","state":"running","uptime_s":150383}],"cron":{"lab_ops":{"at":"2026-10-28T07:13:03+00:00","exit":0,"seconds":1.4},"lab_watchdog":{"at":"2026-10-28T07:10:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-28T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T07:13:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T07:13:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
