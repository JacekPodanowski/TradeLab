# VPS · 2026-10-28 15:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 54m · restarts 14 · CPU 0.0% · mem 36 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 9d 22h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4h 55m · restarts 49 · CPU 26.9% · mem 113 MiB of 256 MiB (44%)
- **db** running (healthy) · up 9d 22h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 4h 35m · restarts 3 · CPU 3.1% · mem 559 MiB of 1152 MiB (49%)
- **lab-api** running (healthy) · up 4h 55m · restarts 14 · CPU 0.9% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 4h 56m · restarts 14 · CPU 3.0% · mem 166 MiB of 256 MiB (65%)
- **research** running · up 4h 55m · restarts 14 · CPU 0.0% · mem 1031 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 1h · restarts 0 · CPU 8.2% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.9 of 95.8 GB used

## Checkout
- main @ 59d7acc (code 28893fa) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 15:15 UTC (0m ago) · HEAD last moved 10-28 15:03 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 15:15 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 15:15 UTC (0m ago), exit 0, 4.4 s
- trader_autodeploy: last 10-28 15:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 15:15 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 15:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T15:16:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"28893fa","commit":"59d7acc","head_moved":"2026-10-28T15:03:52+00:00","last_fetch":"2026-10-28T15:15:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":36.4,"restarts":14,"service":"analyzer","state":"running","uptime_s":17693},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":859840},{"commit":null,"cpu_pct":26.9,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":112.9,"restarts":49,"service":"dashboard","state":"running","uptime_s":17741},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.2,"restarts":0,"service":"db","state":"running","uptime_s":859840},{"commit":null,"cpu_pct":3.06,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":559.3,"restarts":3,"service":"harvester","state":"running","uptime_s":16533},{"commit":null,"cpu_pct":0.9,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.8,"restarts":14,"service":"lab-api","state":"running","uptime_s":17725},{"commit":null,"cpu_pct":2.96,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":166.3,"restarts":14,"service":"lab-sync","state":"running","uptime_s":17773},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1031.2,"restarts":14,"service":"research","state":"running","uptime_s":17741},{"commit":"efc9857b8379","cpu_pct":8.18,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.4,"restarts":0,"service":"trader","state":"running","uptime_s":179306}],"cron":{"lab_ops":{"at":"2026-10-28T15:15:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T15:15:06+00:00","exit":0,"seconds":4.4},"trader_autodeploy":{"at":"2026-10-28T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T15:15:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T15:15:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
