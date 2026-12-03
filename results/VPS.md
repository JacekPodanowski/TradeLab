# VPS · 2026-12-03 20:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 22h · restarts 0 · CPU 0.0% · mem 247 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 46d 4h · restarts 0 · CPU 3.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 32d 4h · restarts 53 · CPU 1.6% · mem 20 MiB of 320 MiB (6%)
- **db** running (healthy) · up 46d 4h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 23d 2h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 22h · restarts 0 · CPU 0.3% · mem 49 MiB of 192 MiB (25%)
- **lab-sync** running · up 3d 22h · restarts 0 · CPU 103.7% · mem 249 MiB of 576 MiB (43%)
- **research** running · up 3d 22h · restarts 0 · CPU 0.0% · mem 1015 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 3d 22h · restarts 0 · CPU 76.5% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.5 of 95.8 GB used

## Checkout
- main @ d924e56 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 12-03 20:49 UTC (0m ago) · HEAD last moved 12-03 20:37 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 20:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-03 20:50 UTC (0m ago), exit 0, 2.0 s
- trader_autodeploy: last 12-03 20:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 20:50 UTC (-1m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 20:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T20:50:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"d924e56","head_moved":"2026-12-03T20:37:26+00:00","last_fetch":"2026-12-03T20:49:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":246.7,"restarts":0,"service":"analyzer","state":"running","uptime_s":340481},{"commit":null,"cpu_pct":3.04,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3990280},{"commit":null,"cpu_pct":1.57,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":20.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2779756},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.8,"restarts":0,"service":"db","state":"running","uptime_s":3990280},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1996340},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":48.6,"restarts":0,"service":"lab-api","state":"running","uptime_s":340481},{"commit":null,"cpu_pct":103.67,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":248.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":340481},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1015.0,"restarts":0,"service":"research","state":"running","uptime_s":340481},{"commit":"efc9857b8379","cpu_pct":76.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.0,"restarts":0,"service":"trader","state":"running","uptime_s":340481}],"cron":{"lab_ops":{"at":"2026-12-03T20:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-03T20:50:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-12-03T20:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T20:50:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T20:50:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
