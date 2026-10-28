# VPS · 2026-10-28 20:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 2m · restarts 14 · CPU 0.0% · mem 82 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 10d 3h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 3m · restarts 49 · CPU 7.1% · mem 99 MiB of 256 MiB (39%)
- **db** running (healthy) · up 10d 3h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (32%)
- **harvester** running · up 14m · restarts 7 · CPU 10.3% · mem 408 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 10h 3m · restarts 14 · CPU 0.9% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 10h 4m · restarts 14 · CPU 0.0% · mem 154 MiB of 256 MiB (60%)
- **research** running · up 10h 3m · restarts 14 · CPU 24.5% · mem 1002 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 6h · restarts 0 · CPU 6.1% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.9 of 95.8 GB used

## Checkout
- main @ c2c0fd0 (code 28893fa) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-28 20:23 UTC (0m ago) · HEAD last moved 10-28 20:19 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 20:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 20:20 UTC (3m ago), exit 0, 3.6 s
- trader_autodeploy: last 10-28 20:07 UTC (17m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 20:23 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 20:24 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T20:24:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"28893fa","commit":"c2c0fd0","head_moved":"2026-10-28T20:19:21+00:00","last_fetch":"2026-10-28T20:23:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":81.9,"restarts":14,"service":"analyzer","state":"running","uptime_s":36174},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":878322},{"commit":null,"cpu_pct":7.07,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":99.2,"restarts":49,"service":"dashboard","state":"running","uptime_s":36223},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.5,"restarts":0,"service":"db","state":"running","uptime_s":878322},{"commit":null,"cpu_pct":10.26,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":408.5,"restarts":7,"service":"harvester","state":"running","uptime_s":846},{"commit":null,"cpu_pct":0.91,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":12.8,"restarts":14,"service":"lab-api","state":"running","uptime_s":36206},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":154.0,"restarts":14,"service":"lab-sync","state":"running","uptime_s":36255},{"commit":null,"cpu_pct":24.51,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1002.0,"restarts":14,"service":"research","state":"running","uptime_s":36222},{"commit":"efc9857b8379","cpu_pct":6.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.8,"restarts":0,"service":"trader","state":"running","uptime_s":197787}],"cron":{"lab_ops":{"at":"2026-10-28T20:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T20:20:06+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-10-28T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T20:24:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T20:23:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
