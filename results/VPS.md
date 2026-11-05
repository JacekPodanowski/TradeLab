# VPS · 2026-11-05 04:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 11h · restarts 2 · CPU 0.0% · mem 253 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 11h · restarts 53 · CPU 2.0% · mem 32 MiB of 256 MiB (12%)
- **db** running (healthy) · up 17d 11h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 8h 16m · restarts 24 · CPU 45.2% · mem 546 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 3d 11h · restarts 2 · CPU 6.5% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 11h · restarts 2 · CPU 0.0% · mem 299 MiB of 512 MiB (58%)
- **research** running · up 3d 11h · restarts 2 · CPU 0.0% · mem 2070 MiB of 4096 MiB (51%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 35.4% · mem 173 MiB of 512 MiB (34%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.1 of 95.8 GB used

## Checkout
- main @ 82c8e5e (code 5dc714a) · behind main 0 (as of the last fetch) · 17 changed tracked file(s)
- last fetch 11-05 03:59 UTC (0m ago) · HEAD last moved 11-05 03:45 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 03:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 04:00 UTC (0m ago), exit 0, 5.4 s
- trader_autodeploy: last 11-05 03:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 03:59 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader dc4e0f5948f4 · Lab ef7034ca0f78 · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 04:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T04:00:07+00:00","checkout":{"behind":0,"branch":"main","changed":17,"code_commit":"5dc714a","commit":"82c8e5e","head_moved":"2026-11-05T03:45:42+00:00","last_fetch":"2026-11-05T03:59:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":253.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":299941},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1510484},{"commit":null,"cpu_pct":1.98,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":31.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":299960},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.0,"restarts":0,"service":"db","state":"running","uptime_s":1510484},{"commit":null,"cpu_pct":45.23,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":545.8,"restarts":24,"service":"harvester","state":"running","uptime_s":29812},{"commit":null,"cpu_pct":6.49,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":299993},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":299.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":299957},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2070.5,"restarts":2,"service":"research","state":"running","uptime_s":299929},{"commit":"efc9857b8379","cpu_pct":35.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":172.8,"restarts":0,"service":"trader","state":"running","uptime_s":301150}],"cron":{"lab_ops":{"at":"2026-11-05T03:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T04:00:07+00:00","exit":0,"seconds":5.4},"trader_autodeploy":{"at":"2026-11-05T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T04:00:07+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dc4e0f5948f4","bundle_pending":null,"lab_bundle":"ef7034ca0f78","last_ok":"2026-11-05T03:59:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
