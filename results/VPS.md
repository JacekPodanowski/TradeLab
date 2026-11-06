# VPS · 2026-11-06 07:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 14h · restarts 2 · CPU 0.0% · mem 269 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 14h · restarts 53 · CPU 0.4% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 18d 14h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 11h 1m · restarts 25 · CPU 11.3% · mem 490 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 4d 14h · restarts 2 · CPU 0.3% · mem 23 MiB of 192 MiB (12%)
- **lab-sync** running · up 4d 14h · restarts 2 · CPU 0.0% · mem 337 MiB of 512 MiB (66%)
- **research** running · up 4d 14h · restarts 2 · CPU 0.0% · mem 1524 MiB of 4096 MiB (37%)
- **trader** running (healthy) · up 4d 14h · restarts 0 · CPU 4.3% · mem 186 MiB of 512 MiB (36%)

## Disk
- data/: 6.78 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 50.0 of 95.8 GB used

## Checkout
- main @ 62bd21f (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-06 07:17 UTC (0m ago) · HEAD last moved 11-06 07:04 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 07:17 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 07:15 UTC (3m ago), exit 0, 4.1 s
- trader_autodeploy: last 11-06 07:07 UTC (10m ago), exit 0, 5.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 07:17 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e760d1c7b3aa · Lab e760d1c7b3aa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 07:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`

```json vps-facts
{"at":"2026-11-06T07:18:06+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"62bd21f","head_moved":"2026-11-06T07:04:14+00:00","last_fetch":"2026-11-06T07:17:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":268.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":398219},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1608763},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":398238},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.3,"restarts":0,"service":"db","state":"running","uptime_s":1608763},{"commit":null,"cpu_pct":11.3,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":490.3,"restarts":25,"service":"harvester","state":"running","uptime_s":39689},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":22.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":398271},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":337.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":398235},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1523.7,"restarts":2,"service":"research","state":"running","uptime_s":398207},{"commit":"efc9857b8379","cpu_pct":4.34,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":186.5,"restarts":0,"service":"trader","state":"running","uptime_s":399428}],"cron":{"lab_ops":{"at":"2026-11-06T07:17:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T07:15:06+00:00","exit":0,"seconds":4.1},"trader_autodeploy":{"at":"2026-11-06T07:07:07+00:00","exit":0,"seconds":5.9}},"disk":{"data_gb":6.78,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":50.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T07:17:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e760d1c7b3aa","bundle_pending":null,"lab_bundle":"e760d1c7b3aa","last_ok":"2026-11-06T07:17:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
