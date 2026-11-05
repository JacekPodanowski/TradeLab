# VPS · 2026-11-05 10:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 17h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 18h · restarts 0 · CPU 27.3% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3d 17h · restarts 53 · CPU 2.5% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 17d 18h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 14h 52m · restarts 24 · CPU 18.5% · mem 480 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 3d 17h · restarts 2 · CPU 1.0% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 3d 17h · restarts 2 · CPU 0.0% · mem 304 MiB of 512 MiB (59%)
- **research** running · up 3d 17h · restarts 2 · CPU 158.4% · mem 1475 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 3d 18h · restarts 0 · CPU 17.4% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.4 of 95.8 GB used

## Checkout
- main @ 4a82137 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-05 10:35 UTC (0m ago) · HEAD last moved 11-05 10:31 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 10:35 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-05 10:35 UTC (1m ago), exit 0, 2.4 s
- trader_autodeploy: last 11-05 10:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 10:35 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 10:35 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T10:36:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"4a82137","head_moved":"2026-11-05T10:31:32+00:00","last_fetch":"2026-11-05T10:35:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":252.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":323697},{"commit":null,"cpu_pct":27.26,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1534241},{"commit":null,"cpu_pct":2.45,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":323716},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.8,"restarts":0,"service":"db","state":"running","uptime_s":1534241},{"commit":null,"cpu_pct":18.54,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":480.5,"restarts":24,"service":"harvester","state":"running","uptime_s":53568},{"commit":null,"cpu_pct":1.02,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":323750},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":304.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":323714},{"commit":null,"cpu_pct":158.41,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1474.6,"restarts":2,"service":"research","state":"running","uptime_s":323685},{"commit":"efc9857b8379","cpu_pct":17.4,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.7,"restarts":0,"service":"trader","state":"running","uptime_s":324907}],"cron":{"lab_ops":{"at":"2026-11-05T10:35:02+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-05T10:35:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-11-05T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T10:35:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T10:35:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
