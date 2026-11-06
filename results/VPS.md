# VPS · 2026-11-06 16:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 0h · restarts 2 · CPU 0.0% · mem 275 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 19d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 5d 0h · restarts 53 · CPU 33.2% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 19d 0h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 20h 33m · restarts 25 · CPU 75.5% · mem 526 MiB of 1152 MiB (46%)
- **lab-api** running (healthy) · up 5d 0h · restarts 2 · CPU 1.7% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 5d 0h · restarts 2 · CPU 3.0% · mem 352 MiB of 512 MiB (69%)
- **research** running · up 5d 0h · restarts 2 · CPU 0.1% · mem 1538 MiB of 4096 MiB (38%)
- **trader** running (healthy) · up 5d 0h · restarts 0 · CPU 23.2% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.78 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 50.2 of 95.8 GB used

## Checkout
- main @ 28c7e2d (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-06 16:49 UTC (0m ago) · HEAD last moved 11-06 16:43 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 16:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 16:50 UTC (0m ago), exit 0, 3.4 s
- trader_autodeploy: last 11-06 16:07 UTC (43m ago), exit 0, 0.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 16:49 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e760d1c7b3aa · Lab e760d1c7b3aa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 16:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`

```json vps-facts
{"at":"2026-11-06T16:50:08+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"28c7e2d","head_moved":"2026-11-06T16:43:25+00:00","last_fetch":"2026-11-06T16:49:48+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":275.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":432541},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1643085},{"commit":null,"cpu_pct":33.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":17.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":432560},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":1643085},{"commit":null,"cpu_pct":75.52,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":526.3,"restarts":25,"service":"harvester","state":"running","uptime_s":74011},{"commit":null,"cpu_pct":1.68,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":432594},{"commit":null,"cpu_pct":3.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":351.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":432558},{"commit":null,"cpu_pct":0.12,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1538.0,"restarts":2,"service":"research","state":"running","uptime_s":432529},{"commit":"efc9857b8379","cpu_pct":23.18,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.2,"restarts":0,"service":"trader","state":"running","uptime_s":433750}],"cron":{"lab_ops":{"at":"2026-11-06T16:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T16:50:08+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-11-06T16:07:03+00:00","exit":0,"seconds":0.3}},"disk":{"data_gb":6.78,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":50.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T16:49:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e760d1c7b3aa","bundle_pending":null,"lab_bundle":"e760d1c7b3aa","last_ok":"2026-11-06T16:49:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
