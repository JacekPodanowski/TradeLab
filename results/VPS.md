# VPS · 2026-10-27 03:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 10m · restarts 4 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 13m · restarts 39 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 11h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (32%)
- **harvester** running · up 26m · restarts 133 · CPU 2.7% · mem 508 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 1h 13m · restarts 4 · CPU 0.3% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 1h 13m · restarts 4 · CPU 0.0% · mem 120 MiB of 256 MiB (47%)
- **research** running · up 1h 12m · restarts 4 · CPU 95.6% · mem 474 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 13h 58m · restarts 0 · CPU 1.2% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.6 of 95.8 GB used

## Checkout
- main @ 47a45fd (code 7b0a69d) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-27 03:25 UTC (0m ago) · HEAD last moved 10-27 03:15 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 03:25 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-27 03:25 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-27 03:07 UTC (18m ago), exit 0, 3.2 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 03:25 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 03:24 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T03:26:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7b0a69d","commit":"47a45fd","head_moved":"2026-10-27T03:15:29+00:00","last_fetch":"2026-10-27T03:25:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":4,"service":"analyzer","state":"running","uptime_s":4206},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":730840},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":39,"service":"dashboard","state":"running","uptime_s":4392},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.6,"restarts":0,"service":"db","state":"running","uptime_s":730840},{"commit":null,"cpu_pct":2.68,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":507.8,"restarts":133,"service":"harvester","state":"running","uptime_s":1606},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.3,"restarts":4,"service":"lab-api","state":"running","uptime_s":4393},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":120.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":4399},{"commit":null,"cpu_pct":95.59,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":474.4,"restarts":4,"service":"research","state":"running","uptime_s":4375},{"commit":"efc9857b8379","cpu_pct":1.19,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.5,"restarts":0,"service":"trader","state":"running","uptime_s":50306}],"cron":{"lab_ops":{"at":"2026-10-27T03:25:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-27T03:25:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-27T03:07:04+00:00","exit":0,"seconds":3.2}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T03:24:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T03:25:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
