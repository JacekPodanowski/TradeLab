# VPS · 2026-11-05 03:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 250 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 10h · restarts 53 · CPU 0.7% · mem 39 MiB of 256 MiB (15%)
- **db** running (healthy) · up 17d 11h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (33%)
- **harvester** running · up 7h 54m · restarts 24 · CPU 126.3% · mem 602 MiB of 1152 MiB (52%)
- **lab-api** running (healthy) · up 3d 10h · restarts 2 · CPU 0.3% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 10h · restarts 2 · CPU 0.3% · mem 294 MiB of 512 MiB (57%)
- **research** running · up 3d 10h · restarts 2 · CPU 0.0% · mem 1672 MiB of 4096 MiB (41%)
- **trader** running (healthy) · up 3d 11h · restarts 0 · CPU 6.2% · mem 182 MiB of 512 MiB (35%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.1 of 95.8 GB used

## Checkout
- main @ 66088df (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-05 03:37 UTC (0m ago) · HEAD last moved 11-05 03:30 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 03:37 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 11-05 03:35 UTC (3m ago), exit 0, 1.0 s
- trader_autodeploy: last 11-05 03:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 03:37 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 4ebb4562d242 · Lab 4ebb4562d242 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 03:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`

```json vps-facts
{"at":"2026-11-05T03:38:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"66088df","head_moved":"2026-11-05T03:30:34+00:00","last_fetch":"2026-11-05T03:37:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":250.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":298618},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1509161},{"commit":null,"cpu_pct":0.65,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":38.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":298637},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.8,"restarts":0,"service":"db","state":"running","uptime_s":1509161},{"commit":null,"cpu_pct":126.29,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":602.4,"restarts":24,"service":"harvester","state":"running","uptime_s":28489},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":298670},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":294.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":298634},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1672.2,"restarts":2,"service":"research","state":"running","uptime_s":298606},{"commit":"efc9857b8379","cpu_pct":6.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":181.6,"restarts":0,"service":"trader","state":"running","uptime_s":299827}],"cron":{"lab_ops":{"at":"2026-11-05T03:37:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-11-05T03:35:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-11-05T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T03:37:44+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4ebb4562d242","bundle_pending":null,"lab_bundle":"4ebb4562d242","last_ok":"2026-11-05T03:37:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
