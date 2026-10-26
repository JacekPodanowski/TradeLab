# VPS · 2026-10-26 21:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 41m · restarts 3 · CPU 0.0% · mem 78 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 44m · restarts 38 · CPU 0.3% · mem 130 MiB of 192 MiB (68%)
- **db** running (healthy) · up 8d 5h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 25m · restarts 126 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 2h 44m · restarts 3 · CPU 0.2% · mem 32 MiB of 192 MiB (17%)
- **lab-sync** running · up 2h 44m · restarts 3 · CPU 0.0% · mem 137 MiB of 256 MiB (54%)
- **research** running · up 2h 43m · restarts 3 · CPU 101.4% · mem 1132 MiB of 4096 MiB (28%)
- **trader** running (healthy) · up 8h 10m · restarts 0 · CPU 0.9% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ 350c66f (code 7abfec0) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-26 21:37 UTC (0m ago) · HEAD last moved 10-26 21:31 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 21:37 UTC (1m ago), exit 0, 0.5 s
- lab_watchdog: last 10-26 21:35 UTC (3m ago), exit 0, 1.8 s
- trader_autodeploy: last 10-26 21:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 21:37 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 21:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T21:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7abfec0","commit":"350c66f","head_moved":"2026-10-26T21:31:22+00:00","last_fetch":"2026-10-26T21:37:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.1,"restarts":3,"service":"analyzer","state":"running","uptime_s":9715},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":709960},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":130.0,"restarts":38,"service":"dashboard","state":"running","uptime_s":9876},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.1,"restarts":0,"service":"db","state":"running","uptime_s":709960},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":15.6,"restarts":126,"service":"harvester","state":"running","uptime_s":1502},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":31.8,"restarts":3,"service":"lab-api","state":"running","uptime_s":9882},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":137.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":9893},{"commit":null,"cpu_pct":101.37,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1132.5,"restarts":3,"service":"research","state":"running","uptime_s":9831},{"commit":"efc9857b8379","cpu_pct":0.9,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.7,"restarts":0,"service":"trader","state":"running","uptime_s":29426}],"cron":{"lab_ops":{"at":"2026-10-26T21:37:02+00:00","exit":0,"seconds":0.5},"lab_watchdog":{"at":"2026-10-26T21:35:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-10-26T21:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T21:37:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T21:37:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
