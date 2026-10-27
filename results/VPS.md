# VPS · 2026-10-27 08:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 41m · restarts 4 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 44m · restarts 39 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 16h · restarts 0 · CPU 6.3% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 2m · restarts 142 · CPU 5.8% · mem 406 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 6h 44m · restarts 4 · CPU 0.5% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 6h 44m · restarts 4 · CPU 0.0% · mem 141 MiB of 256 MiB (55%)
- **research** running · up 6h 43m · restarts 4 · CPU 229.6% · mem 3123 MiB of 4096 MiB (76%)
- **trader** running (healthy) · up 19h 29m · restarts 0 · CPU 5.1% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.39 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 1e25b8f (code 7b0a69d) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-27 08:56 UTC (0m ago) · HEAD last moved 10-27 08:44 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 08:56 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-27 08:55 UTC (1m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-27 08:07 UTC (49m ago), exit 0, 5.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 08:56 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 33 task(s), about 0.0 h · status 10-27 08:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T08:57:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7b0a69d","commit":"1e25b8f","head_moved":"2026-10-27T08:44:03+00:00","last_fetch":"2026-10-27T08:56:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":24065},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":750700},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":39,"service":"dashboard","state":"running","uptime_s":24252},{"commit":null,"cpu_pct":6.27,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.8,"restarts":0,"service":"db","state":"running","uptime_s":750700},{"commit":null,"cpu_pct":5.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":406.0,"restarts":142,"service":"harvester","state":"running","uptime_s":174},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":4,"service":"lab-api","state":"running","uptime_s":24253},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":141.1,"restarts":4,"service":"lab-sync","state":"running","uptime_s":24259},{"commit":null,"cpu_pct":229.62,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":3123.2,"restarts":4,"service":"research","state":"running","uptime_s":24235},{"commit":"efc9857b8379","cpu_pct":5.08,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":203.8,"restarts":0,"service":"trader","state":"running","uptime_s":70166}],"cron":{"lab_ops":{"at":"2026-10-27T08:56:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-27T08:55:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-27T08:07:07+00:00","exit":0,"seconds":5.6}},"disk":{"data_gb":6.39,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":33,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T08:56:33+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T08:56:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
