# VPS · 2026-10-28 18:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 1m · restarts 14 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 2m · restarts 49 · CPU 1.1% · mem 100 MiB of 256 MiB (39%)
- **db** running (healthy) · up 10d 1h · restarts 0 · CPU 0.8% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 1h 13m · restarts 5 · CPU 8.2% · mem 446 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 8h 2m · restarts 14 · CPU 0.4% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 8h 3m · restarts 14 · CPU 15.3% · mem 140 MiB of 256 MiB (54%)
- **research** running · up 8h 2m · restarts 14 · CPU 0.0% · mem 1003 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 4h · restarts 0 · CPU 9.5% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.6 of 95.8 GB used

## Checkout
- main @ ef5c626 (code 28893fa) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-28 18:23 UTC (-1m ago) · HEAD last moved 10-28 18:12 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 18:22 UTC (1m ago), exit 0, 1.0 s
- lab_watchdog: last 10-28 18:20 UTC (2m ago), exit 0, 6.0 s
- trader_autodeploy: last 10-28 18:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 18:23 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 18:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T18:23:06+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"28893fa","commit":"ef5c626","head_moved":"2026-10-28T18:12:31+00:00","last_fetch":"2026-10-28T18:23:09+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":73.6,"restarts":14,"service":"analyzer","state":"running","uptime_s":28915},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":871062},{"commit":null,"cpu_pct":1.11,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":99.9,"restarts":49,"service":"dashboard","state":"running","uptime_s":28964},{"commit":null,"cpu_pct":0.79,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.2,"restarts":0,"service":"db","state":"running","uptime_s":871062},{"commit":null,"cpu_pct":8.21,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":445.8,"restarts":5,"service":"harvester","state":"running","uptime_s":4431},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.9,"restarts":14,"service":"lab-api","state":"running","uptime_s":28947},{"commit":null,"cpu_pct":15.35,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":139.5,"restarts":14,"service":"lab-sync","state":"running","uptime_s":28996},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1003.0,"restarts":14,"service":"research","state":"running","uptime_s":28963},{"commit":"efc9857b8379","cpu_pct":9.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.1,"restarts":0,"service":"trader","state":"running","uptime_s":190528}],"cron":{"lab_ops":{"at":"2026-10-28T18:22:03+00:00","exit":0,"seconds":1.0},"lab_watchdog":{"at":"2026-10-28T18:20:08+00:00","exit":0,"seconds":6.0},"trader_autodeploy":{"at":"2026-10-28T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T18:23:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T18:23:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
