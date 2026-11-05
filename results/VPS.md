# VPS · 2026-11-05 14:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 21h · restarts 2 · CPU 0.0% · mem 250 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 21h · restarts 53 · CPU 0.6% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 17d 21h · restarts 0 · CPU 12.4% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 18h 21m · restarts 24 · CPU 5.7% · mem 560 MiB of 1152 MiB (49%)
- **lab-api** running (healthy) · up 3d 21h · restarts 2 · CPU 0.3% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 3d 21h · restarts 2 · CPU 0.3% · mem 316 MiB of 512 MiB (62%)
- **research** running · up 3d 21h · restarts 2 · CPU 0.0% · mem 1488 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 3d 21h · restarts 0 · CPU 30.3% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.5 of 95.8 GB used

## Checkout
- main @ 25136b7 (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-05 14:04 UTC (0m ago) · HEAD last moved 11-05 13:51 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 14:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 14:05 UTC (0m ago), exit 0, 3.2 s
- trader_autodeploy: last 11-05 13:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 14:04 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 675a405be03f · Lab 675a405be03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 14:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T14:05:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"25136b7","head_moved":"2026-11-05T13:51:45+00:00","last_fetch":"2026-11-05T14:04:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":250.5,"restarts":2,"service":"analyzer","state":"running","uptime_s":336237},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":1546781},{"commit":null,"cpu_pct":0.58,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":336256},{"commit":null,"cpu_pct":12.4,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.6,"restarts":0,"service":"db","state":"running","uptime_s":1546781},{"commit":null,"cpu_pct":5.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":560.1,"restarts":24,"service":"harvester","state":"running","uptime_s":66109},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":336290},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":316.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":336254},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1487.9,"restarts":2,"service":"research","state":"running","uptime_s":336226},{"commit":"efc9857b8379","cpu_pct":30.34,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.0,"restarts":0,"service":"trader","state":"running","uptime_s":337447}],"cron":{"lab_ops":{"at":"2026-11-05T14:04:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T14:05:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-11-05T13:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T14:04:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"675a405be03f","bundle_pending":null,"lab_bundle":"675a405be03f","last_ok":"2026-11-05T14:04:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
