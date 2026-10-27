# VPS · 2026-10-27 23:11 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 44m · restarts 8 · CPU 0.0% · mem 163 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 9d 6h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 48m · restarts 43 · CPU 0.9% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 9d 6h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 33m · restarts 1 · CPU 4.9% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 8h 48m · restarts 8 · CPU 0.8% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 8h 48m · restarts 8 · CPU 0.0% · mem 142 MiB of 256 MiB (56%)
- **research** running · up 8h 47m · restarts 8 · CPU 114.4% · mem 1048 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 1d 9h · restarts 0 · CPU 1.8% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.0 of 95.8 GB used

## Checkout
- main @ 55a6afd (code 647d902) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-27 23:10 UTC (0m ago) · HEAD last moved 10-27 23:04 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 23:10 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 23:10 UTC (1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-27 23:07 UTC (4m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 23:10 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 4eeec225bd52 · Lab 4eeec225bd52 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 23:08 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T23:11:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"647d902","commit":"55a6afd","head_moved":"2026-10-27T23:04:33+00:00","last_fetch":"2026-10-27T23:10:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":162.6,"restarts":8,"service":"analyzer","state":"running","uptime_s":31485},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":801940},{"commit":null,"cpu_pct":0.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.0,"restarts":43,"service":"dashboard","state":"running","uptime_s":31722},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.3,"restarts":0,"service":"db","state":"running","uptime_s":801940},{"commit":null,"cpu_pct":4.9,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.3,"restarts":1,"service":"harvester","state":"running","uptime_s":2024},{"commit":null,"cpu_pct":0.78,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":8,"service":"lab-api","state":"running","uptime_s":31717},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":142.2,"restarts":8,"service":"lab-sync","state":"running","uptime_s":31722},{"commit":null,"cpu_pct":114.37,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1047.6,"restarts":8,"service":"research","state":"running","uptime_s":31638},{"commit":"efc9857b8379","cpu_pct":1.84,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.2,"restarts":0,"service":"trader","state":"running","uptime_s":121406}],"cron":{"lab_ops":{"at":"2026-10-27T23:10:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T23:10:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-27T23:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T23:08:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4eeec225bd52","bundle_pending":null,"lab_bundle":"4eeec225bd52","last_ok":"2026-10-27T23:10:49+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
