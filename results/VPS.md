# VPS · 2026-10-27 01:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 4m · restarts 3 · CPU 0.0% · mem 160 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 8d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 7m · restarts 38 · CPU 0.2% · mem 127 MiB of 192 MiB (66%)
- **db** running (healthy) · up 8d 8h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 1h 3m · restarts 130 · CPU 5.0% · mem 569 MiB of 1152 MiB (49%)
- **lab-api** running (healthy) · up 6h 7m · restarts 3 · CPU 0.2% · mem 35 MiB of 192 MiB (18%)
- **lab-sync** running · up 6h 7m · restarts 3 · CPU 0.0% · mem 143 MiB of 256 MiB (56%)
- **research** running · up 6h 6m · restarts 3 · CPU 103.2% · mem 923 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 11h 33m · restarts 0 · CPU 4.3% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.6 of 95.8 GB used

## Checkout
- main @ 0b676e6 (code 7abfec0) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-27 01:00 UTC (0m ago) · HEAD last moved 10-27 00:55 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-27 01:00 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-27 01:00 UTC (1m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-27 00:07 UTC (53m ago), exit 0, 4.5 s

## Trader
- primary: <hidden> · OFFLINE (lab-sync saw it 10-27 00:59 UTC (1m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 01:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T01:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"7abfec0","commit":"0b676e6","head_moved":"2026-10-27T00:55:13+00:00","last_fetch":"2026-10-27T01:00:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":160.2,"restarts":3,"service":"analyzer","state":"running","uptime_s":21895},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":722140},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":126.9,"restarts":38,"service":"dashboard","state":"running","uptime_s":22056},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":722140},{"commit":null,"cpu_pct":5.04,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":568.6,"restarts":130,"service":"harvester","state":"running","uptime_s":3824},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":35.0,"restarts":3,"service":"lab-api","state":"running","uptime_s":22062},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":143.3,"restarts":3,"service":"lab-sync","state":"running","uptime_s":22073},{"commit":null,"cpu_pct":103.2,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":923.0,"restarts":3,"service":"research","state":"running","uptime_s":22011},{"commit":"efc9857b8379","cpu_pct":4.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.7,"restarts":0,"service":"trader","state":"running","uptime_s":41606}],"cron":{"lab_ops":{"at":"2026-10-27T01:00:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-27T01:00:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-27T00:07:06+00:00","exit":0,"seconds":4.5}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T01:00:29+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T00:59:21+00:00","mode":"<hidden>","online":false,"orders":0,"positions":8,"role":"primary"}}
```
