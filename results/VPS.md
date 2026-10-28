# VPS · 2026-10-28 06:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 9m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 10m · restarts 45 · CPU 1.4% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 14h · restarts 0 · CPU 8.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 7m · restarts 11 · CPU 3.5% · mem 446 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 4h 10m · restarts 10 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 4h 11m · restarts 10 · CPU 92.3% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 4h 8m · restarts 10 · CPU 107.8% · mem 923 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 1d 17h · restarts 0 · CPU 21.6% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.9 of 95.8 GB used

## Checkout
- main @ 82cf118 (code b3f3a57) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-28 06:29 UTC (0m ago) · HEAD last moved 10-28 06:16 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer b3f3a57 · dashboard b3f3a57 · lab-api b3f3a57 · lab-sync b3f3a57 · research b3f3a57 · trader efc9857 · main's code b3f3a57

## Cron
- lab_ops: last 10-28 06:29 UTC (0m ago), exit 0, 2.9 s
- lab_watchdog: last 10-28 06:30 UTC (-1m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-28 06:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 06:30 UTC (-1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 88fd837112b6 · Lab 88fd837112b6 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 06:28 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T06:30:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"b3f3a57","commit":"82cf118","head_moved":"2026-10-28T06:16:25+00:00","last_fetch":"2026-10-28T06:29:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"b3f3a57","dashboard":"b3f3a57","lab-api":"b3f3a57","lab-sync":"b3f3a57","research":"b3f3a57","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":14941},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":828278},{"commit":null,"cpu_pct":1.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":45,"service":"dashboard","state":"running","uptime_s":15024},{"commit":null,"cpu_pct":8.03,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.3,"restarts":0,"service":"db","state":"running","uptime_s":828278},{"commit":null,"cpu_pct":3.49,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":445.9,"restarts":11,"service":"harvester","state":"running","uptime_s":468},{"commit":null,"cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":10,"service":"lab-api","state":"running","uptime_s":15021},{"commit":null,"cpu_pct":92.35,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.9,"restarts":10,"service":"lab-sync","state":"running","uptime_s":15063},{"commit":null,"cpu_pct":107.78,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":922.8,"restarts":10,"service":"research","state":"running","uptime_s":14935},{"commit":"efc9857b8379","cpu_pct":21.57,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":207.2,"restarts":0,"service":"trader","state":"running","uptime_s":147744}],"cron":{"lab_ops":{"at":"2026-10-28T06:29:05+00:00","exit":0,"seconds":2.9},"lab_watchdog":{"at":"2026-10-28T06:30:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-28T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T06:28:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"88fd837112b6","bundle_pending":null,"lab_bundle":"88fd837112b6","last_ok":"2026-10-28T06:30:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
