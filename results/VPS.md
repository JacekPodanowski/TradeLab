# VPS · 2026-10-27 02:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7m · restarts 4 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10m · restarts 39 · CPU 1.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 9h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (32%)
- **harvester** running · up 3m · restarts 132 · CPU 3.3% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 10m · restarts 4 · CPU 0.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 10m · restarts 4 · CPU 0.0% · mem 109 MiB of 256 MiB (42%)
- **research** running · up 9m · restarts 4 · CPU 13.2% · mem 287 MiB of 4096 MiB (7%)
- **trader** running (healthy) · up 12h 55m · restarts 0 · CPU 13.2% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.6 of 95.8 GB used

## Checkout
- main @ 9057cd5 (code 7b0a69d) · behind main 0 (as of the last fetch) · 19 changed tracked file(s)
- last fetch 10-27 02:22 UTC (0m ago) · HEAD last moved 10-27 02:12 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 02:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 02:20 UTC (2m ago), exit 0, 4.3 s
- trader_autodeploy: last 10-27 02:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 02:22 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 02:23 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T02:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":19,"code_commit":"7b0a69d","commit":"9057cd5","head_moved":"2026-10-27T02:12:50+00:00","last_fetch":"2026-10-27T02:22:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":4,"service":"analyzer","state":"running","uptime_s":425},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":727060},{"commit":null,"cpu_pct":1.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":39,"service":"dashboard","state":"running","uptime_s":612},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.5,"restarts":0,"service":"db","state":"running","uptime_s":727060},{"commit":null,"cpu_pct":3.34,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.2,"restarts":132,"service":"harvester","state":"running","uptime_s":229},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.8,"restarts":4,"service":"lab-api","state":"running","uptime_s":612},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":619},{"commit":null,"cpu_pct":13.17,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":286.7,"restarts":4,"service":"research","state":"running","uptime_s":595},{"commit":"efc9857b8379","cpu_pct":13.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.4,"restarts":0,"service":"trader","state":"running","uptime_s":46526}],"cron":{"lab_ops":{"at":"2026-10-27T02:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T02:20:05+00:00","exit":0,"seconds":4.3},"trader_autodeploy":{"at":"2026-10-27T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T02:23:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T02:22:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
