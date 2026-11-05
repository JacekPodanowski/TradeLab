# VPS · 2026-11-05 02:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 250 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 10h · restarts 53 · CPU 0.8% · mem 42 MiB of 256 MiB (16%)
- **db** running (healthy) · up 17d 10h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 7h 10m · restarts 24 · CPU 6.8% · mem 533 MiB of 1152 MiB (46%)
- **lab-api** running (healthy) · up 3d 10h · restarts 2 · CPU 0.2% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 302 MiB of 512 MiB (59%)
- **research** running · up 3d 10h · restarts 2 · CPU 102.0% · mem 1127 MiB of 4096 MiB (28%)
- **trader** running (healthy) · up 3d 10h · restarts 0 · CPU 3.0% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.0 of 95.8 GB used

## Checkout
- main @ c5b5ed2 (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-05 02:53 UTC (0m ago) · HEAD last moved 11-05 02:43 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 02:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 02:50 UTC (4m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-05 02:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 02:53 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 80d576b3cb46 · Lab 80d576b3cb46 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 02:52 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T02:54:03+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"c5b5ed2","head_moved":"2026-11-05T02:43:48+00:00","last_fetch":"2026-11-05T02:53:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":250.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":295976},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1506520},{"commit":null,"cpu_pct":0.81,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":41.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":295995},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":1506520},{"commit":null,"cpu_pct":6.85,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":533.1,"restarts":24,"service":"harvester","state":"running","uptime_s":25847},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":296028},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":302.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":295992},{"commit":null,"cpu_pct":101.96,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1127.4,"restarts":2,"service":"research","state":"running","uptime_s":295964},{"commit":"efc9857b8379","cpu_pct":2.95,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.6,"restarts":0,"service":"trader","state":"running","uptime_s":297185}],"cron":{"lab_ops":{"at":"2026-11-05T02:53:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T02:50:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-05T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T02:52:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"80d576b3cb46","bundle_pending":null,"lab_bundle":"80d576b3cb46","last_ok":"2026-11-05T02:53:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
