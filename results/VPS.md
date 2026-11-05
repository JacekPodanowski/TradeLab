# VPS · 2026-11-05 05:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 12h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 12h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 3d 12h · restarts 53 · CPU 0.5% · mem 29 MiB of 256 MiB (11%)
- **db** running (healthy) · up 17d 12h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 9h 33m · restarts 24 · CPU 10.6% · mem 510 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 3d 12h · restarts 2 · CPU 1.1% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 12h · restarts 2 · CPU 2.8% · mem 272 MiB of 512 MiB (53%)
- **research** running · up 3d 12h · restarts 2 · CPU 1.6% · mem 1625 MiB of 4096 MiB (40%)
- **trader** running (healthy) · up 3d 12h · restarts 0 · CPU 18.3% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.72 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.2 of 95.8 GB used

## Checkout
- main @ ba72118 (code 5dc714a) · behind main 0 (as of the last fetch) · 15 changed tracked file(s)
- last fetch 11-05 05:16 UTC (0m ago) · HEAD last moved 11-05 05:04 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 05:16 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-05 05:15 UTC (1m ago), exit 0, 3.6 s
- trader_autodeploy: last 11-05 05:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 05:16 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader dba4aff0572e · Lab dba4aff0572e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 05:16 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T05:17:03+00:00","checkout":{"behind":0,"branch":"main","changed":15,"code_commit":"5dc714a","commit":"ba72118","head_moved":"2026-11-05T05:04:19+00:00","last_fetch":"2026-11-05T05:16:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":304557},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1515100},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":28.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":304576},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.5,"restarts":0,"service":"db","state":"running","uptime_s":1515100},{"commit":null,"cpu_pct":10.63,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":510.1,"restarts":24,"service":"harvester","state":"running","uptime_s":34428},{"commit":null,"cpu_pct":1.1,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":304609},{"commit":null,"cpu_pct":2.75,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":272.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":304573},{"commit":null,"cpu_pct":1.6,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1625.1,"restarts":2,"service":"research","state":"running","uptime_s":304545},{"commit":"efc9857b8379","cpu_pct":18.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.9,"restarts":0,"service":"trader","state":"running","uptime_s":305766}],"cron":{"lab_ops":{"at":"2026-11-05T05:16:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-05T05:15:04+00:00","exit":0,"seconds":3.6},"trader_autodeploy":{"at":"2026-11-05T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.72,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T05:16:53+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dba4aff0572e","bundle_pending":null,"lab_bundle":"dba4aff0572e","last_ok":"2026-11-05T05:16:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
