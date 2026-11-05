# VPS · 2026-11-05 04:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 12h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 12h · restarts 53 · CPU 0.2% · mem 33 MiB of 256 MiB (13%)
- **db** running (healthy) · up 17d 12h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 9h 11m · restarts 24 · CPU 133.8% · mem 362 MiB of 1152 MiB (31%)
- **lab-api** running (healthy) · up 3d 12h · restarts 2 · CPU 0.2% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 12h · restarts 2 · CPU 0.0% · mem 300 MiB of 512 MiB (59%)
- **research** running · up 3d 12h · restarts 2 · CPU 410.0% · mem 2496 MiB of 4096 MiB (61%)
- **trader** running (healthy) · up 3d 12h · restarts 0 · CPU 12.3% · mem 213 MiB of 512 MiB (42%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.1 of 95.8 GB used

## Checkout
- main @ 65519ad (code 5dc714a) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 11-05 04:54 UTC (0m ago) · HEAD last moved 11-05 04:48 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 04:54 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 11-05 04:55 UTC (0m ago), exit 0, 2.4 s
- trader_autodeploy: last 11-05 04:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 04:54 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 47613c093f12 · Lab 47613c093f12 · the same

## Research
- ON (default: default on) · queue 7 task(s), about 0.0 h · status 11-05 04:55 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T04:55:04+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"5dc714a","commit":"65519ad","head_moved":"2026-11-05T04:48:25+00:00","last_fetch":"2026-11-05T04:54:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":303237},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1513780},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":33.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":303256},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.7,"restarts":0,"service":"db","state":"running","uptime_s":1513780},{"commit":null,"cpu_pct":133.83,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":362.1,"restarts":24,"service":"harvester","state":"running","uptime_s":33108},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":303289},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":299.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":303253},{"commit":null,"cpu_pct":410.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2495.5,"restarts":2,"service":"research","state":"running","uptime_s":303225},{"commit":"efc9857b8379","cpu_pct":12.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.7,"restarts":0,"service":"trader","state":"running","uptime_s":304446}],"cron":{"lab_ops":{"at":"2026-11-05T04:54:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-11-05T04:55:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-11-05T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":7,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T04:55:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"47613c093f12","bundle_pending":null,"lab_bundle":"47613c093f12","last_ok":"2026-11-05T04:54:41+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
