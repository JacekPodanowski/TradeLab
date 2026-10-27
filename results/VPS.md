# VPS · 2026-10-27 19:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 12m · restarts 8 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 16m · restarts 43 · CPU 0.3% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 3h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 32m · restarts 13 · CPU 24.6% · mem 422 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 5h 16m · restarts 8 · CPU 0.4% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 5h 16m · restarts 8 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 5h 15m · restarts 8 · CPU 0.0% · mem 692 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 6h · restarts 0 · CPU 29.4% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.0 of 95.8 GB used

## Checkout
- main @ 80bd94c (code 647d902) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-27 19:38 UTC (0m ago) · HEAD last moved 10-27 19:23 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 19:38 UTC (0m ago), exit 0, 1.8 s
- lab_watchdog: last 10-27 19:35 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-27 19:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 19:38 UTC (0m ago)) · broker connected · 17 position(s), 0 order(s)
- bundle: Trader 4eeec225bd52 · Lab 4eeec225bd52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 19:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T19:39:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"647d902","commit":"80bd94c","head_moved":"2026-10-27T19:23:56+00:00","last_fetch":"2026-10-27T19:38:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":8,"service":"analyzer","state":"running","uptime_s":18764},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":789218},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.9,"restarts":43,"service":"dashboard","state":"running","uptime_s":19001},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.4,"restarts":0,"service":"db","state":"running","uptime_s":789218},{"commit":null,"cpu_pct":24.56,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":422.4,"restarts":13,"service":"harvester","state":"running","uptime_s":1969},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.8,"restarts":8,"service":"lab-api","state":"running","uptime_s":18996},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.2,"restarts":8,"service":"lab-sync","state":"running","uptime_s":19001},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":691.7,"restarts":8,"service":"research","state":"running","uptime_s":18917},{"commit":"efc9857b8379","cpu_pct":29.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.4,"restarts":0,"service":"trader","state":"running","uptime_s":108684}],"cron":{"lab_ops":{"at":"2026-10-27T19:38:03+00:00","exit":0,"seconds":1.8},"lab_watchdog":{"at":"2026-10-27T19:35:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-27T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T19:38:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4eeec225bd52","bundle_pending":null,"lab_bundle":"4eeec225bd52","last_ok":"2026-10-27T19:38:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":17,"role":"primary"}}
```
