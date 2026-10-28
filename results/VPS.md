# VPS · 2026-10-28 11:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 14m · restarts 14 · CPU 0.0% · mem 32 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 9d 19h · restarts 0 · CPU 9.6% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 15m · restarts 49 · CPU 0.9% · mem 98 MiB of 256 MiB (38%)
- **db** running (healthy) · up 9d 19h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 55m · restarts 3 · CPU 6.0% · mem 426 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 1h 15m · restarts 14 · CPU 0.2% · mem 46 MiB of 192 MiB (24%)
- **lab-sync** running · up 1h 16m · restarts 14 · CPU 0.0% · mem 125 MiB of 256 MiB (49%)
- **research** running · up 1h 15m · restarts 14 · CPU 125.9% · mem 2735 MiB of 4096 MiB (67%)
- **trader** running (healthy) · up 1d 22h · restarts 0 · CPU 4.9% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ 88afb45 (code 28893fa) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-28 11:35 UTC (0m ago) · HEAD last moved 10-28 11:22 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 11:35 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 11:35 UTC (1m ago), exit 0, 0.7 s
- trader_autodeploy: last 10-28 11:07 UTC (28m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 11:35 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader b0a599cf732e · Lab b0a599cf732e · the same

## Research
- ON (default: default on) · queue 15 task(s), about 0.0 h · status 10-28 11:34 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T11:36:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"28893fa","commit":"88afb45","head_moved":"2026-10-28T11:22:48+00:00","last_fetch":"2026-10-28T11:35:33+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":32.5,"restarts":14,"service":"analyzer","state":"running","uptime_s":4494},{"commit":null,"cpu_pct":9.57,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":846641},{"commit":null,"cpu_pct":0.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":98.1,"restarts":49,"service":"dashboard","state":"running","uptime_s":4543},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.0,"restarts":0,"service":"db","state":"running","uptime_s":846641},{"commit":null,"cpu_pct":5.98,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":425.8,"restarts":3,"service":"harvester","state":"running","uptime_s":3335},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":45.5,"restarts":14,"service":"lab-api","state":"running","uptime_s":4526},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":124.9,"restarts":14,"service":"lab-sync","state":"running","uptime_s":4574},{"commit":null,"cpu_pct":125.94,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2735.1,"restarts":14,"service":"research","state":"running","uptime_s":4542},{"commit":"efc9857b8379","cpu_pct":4.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.7,"restarts":0,"service":"trader","state":"running","uptime_s":166107}],"cron":{"lab_ops":{"at":"2026-10-28T11:35:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T11:35:02+00:00","exit":0,"seconds":0.7},"trader_autodeploy":{"at":"2026-10-28T11:07:08+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":15,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T11:34:14+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0a599cf732e","bundle_pending":null,"lab_bundle":"b0a599cf732e","last_ok":"2026-10-28T11:35:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
