# VPS · 2026-10-24 20:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 56m · restarts 9 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 3h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5h 58m · restarts 31 · CPU 0.5% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 3h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 39m · restarts 56 · CPU 3.4% · mem 379 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 5h 58m · restarts 9 · CPU 0.2% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 5h 59m · restarts 9 · CPU 0.0% · mem 102 MiB of 256 MiB (40%)
- **research** running · up 5h 58m · restarts 9 · CPU 6.8% · mem 321 MiB of 6144 MiB (5%)
- **trader** running (healthy) · up 2d 9h · restarts 0 · CPU 0.6% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 9029e29 (code c94e2b4) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 20:16 UTC (0m ago) · HEAD last moved 10-24 20:06 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 20:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 20:15 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-24 20:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 20:16 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 20:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T20:17:13+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"c94e2b4","commit":"9029e29","head_moved":"2026-10-24T20:06:02+00:00","last_fetch":"2026-10-24T20:16:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.5,"restarts":9,"service":"analyzer","state":"running","uptime_s":21384},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":532310},{"commit":null,"cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":21521},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":532310},{"commit":null,"cpu_pct":3.35,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":379.2,"restarts":56,"service":"harvester","state":"running","uptime_s":2380},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":21514},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":102.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":21554},{"commit":null,"cpu_pct":6.83,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":321.4,"restarts":9,"service":"research","state":"running","uptime_s":21516},{"commit":"efc9857b8379","cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.3,"restarts":0,"service":"trader","state":"running","uptime_s":208525}],"cron":{"lab_ops":{"at":"2026-10-24T20:16:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T20:15:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-24T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T20:16:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T20:16:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
