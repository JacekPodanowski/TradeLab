# VPS · 2026-11-05 08:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 15h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 15h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (1%)
- **dashboard** running (healthy) · up 3d 15h · restarts 53 · CPU 0.3% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 17d 15h · restarts 0 · CPU 0.0% · mem 27 MiB of 128 MiB (21%)
- **harvester** running · up 12h 18m · restarts 24 · CPU 3.1% · mem 424 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 3d 15h · restarts 2 · CPU 5.0% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 3d 15h · restarts 2 · CPU 0.0% · mem 278 MiB of 512 MiB (54%)
- **research** running · up 3d 15h · restarts 2 · CPU 0.0% · mem 1468 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 3d 15h · restarts 0 · CPU 6.0% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.74 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.3 of 95.8 GB used

## Checkout
- main @ 6f59ae4 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-05 08:01 UTC (0m ago) · HEAD last moved 11-05 07:57 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 08:01 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 08:00 UTC (2m ago), exit 0, 2.2 s
- trader_autodeploy: last 11-05 07:07 UTC (54m ago), exit 0, 3.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 08:01 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 08:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T08:02:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"6f59ae4","head_moved":"2026-11-05T07:57:01+00:00","last_fetch":"2026-11-05T08:01:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":252.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":314458},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1525001},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":314476},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":27.0,"restarts":0,"service":"db","state":"running","uptime_s":1525001},{"commit":null,"cpu_pct":3.11,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":424.3,"restarts":24,"service":"harvester","state":"running","uptime_s":44329},{"commit":null,"cpu_pct":4.95,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":314510},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":277.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":314474},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1468.4,"restarts":2,"service":"research","state":"running","uptime_s":314446},{"commit":"efc9857b8379","cpu_pct":6.04,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.4,"restarts":0,"service":"trader","state":"running","uptime_s":315667}],"cron":{"lab_ops":{"at":"2026-11-05T08:01:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T08:00:04+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-11-05T07:07:05+00:00","exit":0,"seconds":3.5}},"disk":{"data_gb":6.74,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T08:02:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T08:01:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
