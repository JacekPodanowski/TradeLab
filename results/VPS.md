# VPS · 2026-10-24 23:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 34m · restarts 9 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 6d 7h · restarts 0 · CPU 15.7% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9h 36m · restarts 31 · CPU 33.7% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 7h · restarts 0 · CPU 12.8% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 11m · restarts 62 · CPU 7.6% · mem 459 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 9h 36m · restarts 9 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)
- **lab-sync** running · up 9h 37m · restarts 9 · CPU 0.0% · mem 132 MiB of 256 MiB (51%)
- **research** running · up 9h 36m · restarts 9 · CPU 0.0% · mem 359 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 13h · restarts 0 · CPU 56.0% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ ed61a24 (code c94e2b4) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 23:54 UTC (0m ago) · HEAD last moved 10-24 23:48 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 23:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 23:55 UTC (0m ago), exit 0, 3.7 s
- trader_autodeploy: last 10-24 23:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 23:54 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 23:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T23:55:06+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"c94e2b4","commit":"ed61a24","head_moved":"2026-10-24T23:48:30+00:00","last_fetch":"2026-10-24T23:54:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.7,"restarts":9,"service":"analyzer","state":"running","uptime_s":34457},{"commit":null,"cpu_pct":15.68,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":545383},{"commit":null,"cpu_pct":33.7,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":34594},{"commit":null,"cpu_pct":12.85,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":545383},{"commit":null,"cpu_pct":7.6,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":459.3,"restarts":62,"service":"harvester","state":"running","uptime_s":669},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":34587},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":131.6,"restarts":9,"service":"lab-sync","state":"running","uptime_s":34627},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":359.0,"restarts":9,"service":"research","state":"running","uptime_s":34589},{"commit":"efc9857b8379","cpu_pct":56.02,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":221598}],"cron":{"lab_ops":{"at":"2026-10-24T23:54:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T23:55:05+00:00","exit":0,"seconds":3.7},"trader_autodeploy":{"at":"2026-10-24T23:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T23:54:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T23:54:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
