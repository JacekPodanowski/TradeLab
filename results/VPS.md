# VPS · 2026-10-24 15:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 24m · restarts 9 · CPU 108.4% · mem 91 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 5d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 26m · restarts 31 · CPU 0.2% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 5d 23h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 13m · restarts 50 · CPU 1.9% · mem 379 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 1h 26m · restarts 9 · CPU 0.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 1h 27m · restarts 9 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 1h 26m · restarts 9 · CPU 0.1% · mem 250 MiB of 6144 MiB (4%)
- **trader** running (healthy) · up 2d 5h · restarts 0 · CPU 23.4% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.2 of 95.8 GB used

## Checkout
- main @ 4fbc3e0 (code c94e2b4) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-24 15:44 UTC (0m ago) · HEAD last moved 10-24 15:36 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-24 15:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 15:45 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-24 15:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 15:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 15:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T15:45:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"c94e2b4","commit":"4fbc3e0","head_moved":"2026-10-24T15:36:31+00:00","last_fetch":"2026-10-24T15:44:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":108.4,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":90.8,"restarts":9,"service":"analyzer","state":"running","uptime_s":5055},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":515981},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":31,"service":"dashboard","state":"running","uptime_s":5192},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.2,"restarts":0,"service":"db","state":"running","uptime_s":515981},{"commit":null,"cpu_pct":1.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":379.2,"restarts":50,"service":"harvester","state":"running","uptime_s":834},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":5185},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.4,"restarts":9,"service":"lab-sync","state":"running","uptime_s":5225},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":249.9,"restarts":9,"service":"research","state":"running","uptime_s":5186},{"commit":"efc9857b8379","cpu_pct":23.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.3,"restarts":0,"service":"trader","state":"running","uptime_s":192196}],"cron":{"lab_ops":{"at":"2026-10-24T15:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T15:45:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-24T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T15:45:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T15:44:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
