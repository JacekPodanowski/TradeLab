# VPS · 2026-10-25 00:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 56m · restarts 9 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 6d 7h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 9h 58m · restarts 31 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 7h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 33m · restarts 62 · CPU 5.0% · mem 451 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 9h 58m · restarts 9 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 9h 59m · restarts 9 · CPU 0.0% · mem 113 MiB of 256 MiB (44%)
- **research** running · up 9h 58m · restarts 9 · CPU 0.9% · mem 380 MiB of 6144 MiB (6%)
- **trader** running (healthy) · up 2d 13h · restarts 0 · CPU 6.9% · mem 222 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ d7a3723 (code c94e2b4) · behind main 0 (as of the last fetch) · 8 changed tracked file(s)
- last fetch 10-25 00:16 UTC (0m ago) · HEAD last moved 10-25 00:04 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-25 00:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 00:15 UTC (2m ago), exit 0, 3.8 s
- trader_autodeploy: last 10-25 00:07 UTC (10m ago), exit 0, 4.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 00:16 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 00:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T00:17:06+00:00","checkout":{"behind":0,"branch":"main","changed":8,"code_commit":"c94e2b4","commit":"d7a3723","head_moved":"2026-10-25T00:04:18+00:00","last_fetch":"2026-10-25T00:16:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.6,"restarts":9,"service":"analyzer","state":"running","uptime_s":35778},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":546703},{"commit":null,"cpu_pct":0.46,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.3,"restarts":31,"service":"dashboard","state":"running","uptime_s":35915},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":546703},{"commit":null,"cpu_pct":4.99,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":450.8,"restarts":62,"service":"harvester","state":"running","uptime_s":1990},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":35907},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":113.3,"restarts":9,"service":"lab-sync","state":"running","uptime_s":35947},{"commit":null,"cpu_pct":0.94,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":379.5,"restarts":9,"service":"research","state":"running","uptime_s":35909},{"commit":"efc9857b8379","cpu_pct":6.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.5,"restarts":0,"service":"trader","state":"running","uptime_s":222919}],"cron":{"lab_ops":{"at":"2026-10-25T00:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T00:15:06+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-10-25T00:07:05+00:00","exit":0,"seconds":4.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T00:17:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-25T00:16:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
