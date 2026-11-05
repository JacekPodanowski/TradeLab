# VPS · 2026-11-05 08:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 15h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3d 15h · restarts 53 · CPU 0.6% · mem 14 MiB of 256 MiB (5%)
- **db** running (healthy) · up 17d 15h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 12h 40m · restarts 24 · CPU 4.4% · mem 461 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 3d 15h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 15h · restarts 2 · CPU 0.2% · mem 291 MiB of 512 MiB (57%)
- **research** running · up 3d 15h · restarts 2 · CPU 103.8% · mem 1461 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 3d 16h · restarts 0 · CPU 4.1% · mem 216 MiB of 512 MiB (42%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.3 of 95.8 GB used

## Checkout
- main @ c43b77e (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-05 08:23 UTC (0m ago) · HEAD last moved 11-05 08:12 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 08:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 08:20 UTC (4m ago), exit 0, 3.4 s
- trader_autodeploy: last 11-05 08:07 UTC (17m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 08:23 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 08:22 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T08:24:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"c43b77e","head_moved":"2026-11-05T08:12:15+00:00","last_fetch":"2026-11-05T08:23:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":252.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":315779},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1526322},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":13.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":315797},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.8,"restarts":0,"service":"db","state":"running","uptime_s":1526322},{"commit":null,"cpu_pct":4.39,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":461.1,"restarts":24,"service":"harvester","state":"running","uptime_s":45650},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":12.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":315831},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":290.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":315795},{"commit":null,"cpu_pct":103.8,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1461.2,"restarts":2,"service":"research","state":"running","uptime_s":315767},{"commit":"efc9857b8379","cpu_pct":4.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":215.8,"restarts":0,"service":"trader","state":"running","uptime_s":316988}],"cron":{"lab_ops":{"at":"2026-11-05T08:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T08:20:05+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-11-05T08:07:01+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T08:22:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T08:23:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
