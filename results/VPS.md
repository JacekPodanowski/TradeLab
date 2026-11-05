# VPS · 2026-11-05 03:27 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 250 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 10h · restarts 53 · CPU 0.2% · mem 39 MiB of 256 MiB (15%)
- **db** running (healthy) · up 17d 11h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 7h 43m · restarts 24 · CPU 7.2% · mem 537 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 3d 10h · restarts 2 · CPU 0.7% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 10h · restarts 2 · CPU 0.2% · mem 297 MiB of 512 MiB (58%)
- **research** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 1673 MiB of 4096 MiB (41%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 3.3% · mem 181 MiB of 512 MiB (35%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.1 of 95.8 GB used

## Checkout
- main @ 036f90c (code 5dc714a) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-05 03:26 UTC (0m ago) · HEAD last moved 11-05 03:15 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 03:26 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 03:25 UTC (1m ago), exit 0, 4.5 s
- trader_autodeploy: last 11-05 03:07 UTC (20m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 03:26 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 4ebb4562d242 · Lab 4ebb4562d242 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 03:26 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T03:27:04+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"5dc714a","commit":"036f90c","head_moved":"2026-11-05T03:15:28+00:00","last_fetch":"2026-11-05T03:26:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":250.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":297958},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1508501},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":38.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":297977},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":1508501},{"commit":null,"cpu_pct":7.17,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":537.1,"restarts":24,"service":"harvester","state":"running","uptime_s":27829},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":298010},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":296.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":297974},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1673.2,"restarts":2,"service":"research","state":"running","uptime_s":297946},{"commit":"efc9857b8379","cpu_pct":3.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":181.2,"restarts":0,"service":"trader","state":"running","uptime_s":299167}],"cron":{"lab_ops":{"at":"2026-11-05T03:26:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T03:25:05+00:00","exit":0,"seconds":4.5},"trader_autodeploy":{"at":"2026-11-05T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T03:26:34+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4ebb4562d242","bundle_pending":null,"lab_bundle":"4ebb4562d242","last_ok":"2026-11-05T03:26:12+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
