# VPS · 2026-11-05 05:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 13h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 13h · restarts 53 · CPU 1.3% · mem 32 MiB of 256 MiB (13%)
- **db** running (healthy) · up 17d 13h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 10h 6m · restarts 24 · CPU 3.8% · mem 544 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 3d 13h · restarts 2 · CPU 1.1% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 3d 13h · restarts 2 · CPU 0.0% · mem 324 MiB of 512 MiB (63%)
- **research** running · up 3d 13h · restarts 2 · CPU 117.3% · mem 2046 MiB of 4096 MiB (50%)
- **trader** running (healthy) · up 3d 13h · restarts 0 · CPU 52.2% · mem 213 MiB of 512 MiB (42%)

## Disk
- data/: 6.72 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.2 of 95.8 GB used

## Checkout
- main @ 0ad205b (code 5dc714a) · behind main 0 (as of the last fetch) · 14 changed tracked file(s)
- last fetch 11-05 05:49 UTC (0m ago) · HEAD last moved 11-05 05:35 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 05:49 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-05 05:50 UTC (0m ago), exit 0, 2.6 s
- trader_autodeploy: last 11-05 05:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 05:49 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 8040e2a9e3c5 · Lab 8040e2a9e3c5 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 05:48 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T05:50:04+00:00","checkout":{"behind":0,"branch":"main","changed":14,"code_commit":"5dc714a","commit":"0ad205b","head_moved":"2026-11-05T05:35:24+00:00","last_fetch":"2026-11-05T05:49:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":306537},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1517081},{"commit":null,"cpu_pct":1.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":32.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":306556},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.7,"restarts":0,"service":"db","state":"running","uptime_s":1517081},{"commit":null,"cpu_pct":3.75,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":544.2,"restarts":24,"service":"harvester","state":"running","uptime_s":36409},{"commit":null,"cpu_pct":1.14,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":306590},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":324.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":306554},{"commit":null,"cpu_pct":117.35,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2046.0,"restarts":2,"service":"research","state":"running","uptime_s":306526},{"commit":"efc9857b8379","cpu_pct":52.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.9,"restarts":0,"service":"trader","state":"running","uptime_s":307747}],"cron":{"lab_ops":{"at":"2026-11-05T05:49:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-05T05:50:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-11-05T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.72,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T05:48:24+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8040e2a9e3c5","bundle_pending":null,"lab_bundle":"8040e2a9e3c5","last_ok":"2026-11-05T05:49:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
