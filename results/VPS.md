# VPS · 2026-11-03 18:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 2h · restarts 2 · CPU 0.0% · mem 208 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 16d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 2h · restarts 53 · CPU 0.5% · mem 76 MiB of 256 MiB (30%)
- **db** running (healthy) · up 16d 2h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 4m · restarts 23 · CPU 0.0% · mem 12 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 2d 2h · restarts 2 · CPU 1.4% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 2h · restarts 2 · CPU 0.1% · mem 222 MiB of 512 MiB (43%)
- **research** running · up 2d 2h · restarts 2 · CPU 0.1% · mem 978 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 2h · restarts 0 · CPU 53.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.6 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.5 of 95.8 GB used

## Checkout
- main @ c860f4a (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-03 18:49 UTC (0m ago) · HEAD last moved 11-03 18:35 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 18:49 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-03 18:50 UTC (-1m ago), exit 0, 2.9 s
- trader_autodeploy: last 11-03 18:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 18:49 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 2d8957d01014 · Lab 2d8957d01014 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-03 18:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`

```json vps-facts
{"at":"2026-11-03T18:50:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"c860f4a","head_moved":"2026-11-03T18:35:18+00:00","last_fetch":"2026-11-03T18:49:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":208.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":180537},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1391080},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":180556},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.8,"restarts":0,"service":"db","state":"running","uptime_s":1391080},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":11.9,"restarts":23,"service":"harvester","state":"running","uptime_s":253},{"commit":null,"cpu_pct":1.4,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":180589},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":221.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":180553},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":977.5,"restarts":2,"service":"research","state":"running","uptime_s":180525},{"commit":"efc9857b8379","cpu_pct":53.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":181746}],"cron":{"lab_ops":{"at":"2026-11-03T18:49:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-03T18:50:04+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-11-03T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.6,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T18:49:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2d8957d01014","bundle_pending":null,"lab_bundle":"2d8957d01014","last_ok":"2026-11-03T18:49:15+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
