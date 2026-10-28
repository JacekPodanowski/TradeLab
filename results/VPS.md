# VPS · 2026-10-28 13:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 37m · restarts 14 · CPU 0.0% · mem 67 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3h 38m · restarts 49 · CPU 0.8% · mem 75 MiB of 256 MiB (29%)
- **db** running (healthy) · up 9d 21h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 3h 18m · restarts 3 · CPU 9.4% · mem 508 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 3h 38m · restarts 14 · CPU 1.0% · mem 20 MiB of 192 MiB (11%)
- **lab-sync** running · up 3h 39m · restarts 14 · CPU 0.0% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 3h 38m · restarts 14 · CPU 238.0% · mem 1347 MiB of 4096 MiB (33%)
- **trader** running (healthy) · up 2d 0h · restarts 0 · CPU 17.9% · mem 202 MiB of 512 MiB (39%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.9 of 95.8 GB used

## Checkout
- main @ f7dbfe1 (code 28893fa) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 10-28 13:58 UTC (0m ago) · HEAD last moved 10-28 13:44 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 13:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 13:55 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-28 13:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 13:58 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 697729e00de6 · Lab 697729e00de6 · the same

## Research
- ON (default: default on) · queue 2 task(s), about 0.0 h · status 10-28 13:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T13:59:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"28893fa","commit":"f7dbfe1","head_moved":"2026-10-28T13:44:33+00:00","last_fetch":"2026-10-28T13:58:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":67.2,"restarts":14,"service":"analyzer","state":"running","uptime_s":13072},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":855220},{"commit":null,"cpu_pct":0.8,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.8,"restarts":49,"service":"dashboard","state":"running","uptime_s":13121},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.5,"restarts":0,"service":"db","state":"running","uptime_s":855220},{"commit":null,"cpu_pct":9.43,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":507.9,"restarts":3,"service":"harvester","state":"running","uptime_s":11913},{"commit":null,"cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":20.4,"restarts":14,"service":"lab-api","state":"running","uptime_s":13105},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":115.9,"restarts":14,"service":"lab-sync","state":"running","uptime_s":13153},{"commit":null,"cpu_pct":237.99,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1346.6,"restarts":14,"service":"research","state":"running","uptime_s":13120},{"commit":"efc9857b8379","cpu_pct":17.86,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.6,"restarts":0,"service":"trader","state":"running","uptime_s":174686}],"cron":{"lab_ops":{"at":"2026-10-28T13:58:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T13:55:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-28T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.9},"errors":{},"research":{"cores_in_use":2,"next_change":null,"queue_eta_h":0.0,"queue_tasks":2,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T13:59:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"697729e00de6","bundle_pending":null,"lab_bundle":"697729e00de6","last_ok":"2026-10-28T13:58:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
