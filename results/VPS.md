# VPS · 2026-10-28 20:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 24m · restarts 14 · CPU 0.0% · mem 81 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 4h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 25m · restarts 49 · CPU 0.9% · mem 99 MiB of 256 MiB (39%)
- **db** running (healthy) · up 10d 4h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (32%)
- **harvester** running · up 36m · restarts 7 · CPU 3.2% · mem 405 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 10h 25m · restarts 14 · CPU 0.2% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 10h 26m · restarts 14 · CPU 0.1% · mem 151 MiB of 256 MiB (59%)
- **research** running · up 10h 25m · restarts 14 · CPU 0.0% · mem 1002 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 7h · restarts 0 · CPU 3.4% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.9 of 95.8 GB used

## Checkout
- main @ 0269cc2 (code 28893fa) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-28 20:45 UTC (0m ago) · HEAD last moved 10-28 20:34 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 20:45 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-28 20:45 UTC (1m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-28 20:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 20:45 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 20:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T20:46:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"28893fa","commit":"0269cc2","head_moved":"2026-10-28T20:34:59+00:00","last_fetch":"2026-10-28T20:45:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.9,"restarts":14,"service":"analyzer","state":"running","uptime_s":37493},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":879640},{"commit":null,"cpu_pct":0.89,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":99.2,"restarts":49,"service":"dashboard","state":"running","uptime_s":37541},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.5,"restarts":0,"service":"db","state":"running","uptime_s":879640},{"commit":null,"cpu_pct":3.22,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":405.4,"restarts":7,"service":"harvester","state":"running","uptime_s":2164},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":12.8,"restarts":14,"service":"lab-api","state":"running","uptime_s":37525},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":150.7,"restarts":14,"service":"lab-sync","state":"running","uptime_s":37573},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1002.0,"restarts":14,"service":"research","state":"running","uptime_s":37540},{"commit":"efc9857b8379","cpu_pct":3.39,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.8,"restarts":0,"service":"trader","state":"running","uptime_s":199106}],"cron":{"lab_ops":{"at":"2026-10-28T20:45:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-28T20:45:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-28T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T20:45:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T20:45:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
