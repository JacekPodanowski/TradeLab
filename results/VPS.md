# VPS · 2026-10-27 19:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 39m · restarts 8 · CPU 3.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 43m · restarts 43 · CPU 1.3% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 2h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 40m · restarts 12 · CPU 6.8% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 4h 43m · restarts 8 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 4h 43m · restarts 8 · CPU 0.0% · mem 127 MiB of 256 MiB (49%)
- **research** running · up 4h 42m · restarts 8 · CPU 0.1% · mem 682 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 5h · restarts 0 · CPU 14.9% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ ef3b3d8 (code 647d902) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-27 19:05 UTC (0m ago) · HEAD last moved 10-27 18:52 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 19:05 UTC (0m ago), exit 0, 2.9 s
- lab_watchdog: last 10-27 19:05 UTC (0m ago), exit 0, 4.2 s
- trader_autodeploy: last 10-27 18:07 UTC (58m ago), exit 0, 4.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 19:05 UTC (0m ago)) · broker connected · 17 position(s), 0 order(s)
- bundle: Trader 4eeec225bd52 · Lab 4eeec225bd52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 19:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T19:06:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"647d902","commit":"ef3b3d8","head_moved":"2026-10-27T18:52:08+00:00","last_fetch":"2026-10-27T19:05:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":3.04,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":8,"service":"analyzer","state":"running","uptime_s":16784},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":787238},{"commit":null,"cpu_pct":1.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":43,"service":"dashboard","state":"running","uptime_s":17021},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.1,"restarts":0,"service":"db","state":"running","uptime_s":787238},{"commit":null,"cpu_pct":6.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":383.8,"restarts":12,"service":"harvester","state":"running","uptime_s":2456},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":8,"service":"lab-api","state":"running","uptime_s":17016},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":126.6,"restarts":8,"service":"lab-sync","state":"running","uptime_s":17021},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":682.5,"restarts":8,"service":"research","state":"running","uptime_s":16937},{"commit":"efc9857b8379","cpu_pct":14.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.1,"restarts":0,"service":"trader","state":"running","uptime_s":106704}],"cron":{"lab_ops":{"at":"2026-10-27T19:05:06+00:00","exit":0,"seconds":2.9},"lab_watchdog":{"at":"2026-10-27T19:05:06+00:00","exit":0,"seconds":4.2},"trader_autodeploy":{"at":"2026-10-27T18:07:07+00:00","exit":0,"seconds":4.8}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T19:05:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4eeec225bd52","bundle_pending":null,"lab_bundle":"4eeec225bd52","last_ok":"2026-10-27T19:05:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":17,"role":"primary"}}
```
