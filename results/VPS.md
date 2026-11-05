# VPS · 2026-11-05 07:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 15h · restarts 2 · CPU 0.0% · mem 253 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 15h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (1%)
- **dashboard** running (healthy) · up 3d 15h · restarts 53 · CPU 0.3% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 17d 15h · restarts 0 · CPU 0.0% · mem 27 MiB of 128 MiB (21%)
- **harvester** running · up 12h 7m · restarts 24 · CPU 4.2% · mem 462 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 3d 15h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 15h · restarts 2 · CPU 0.0% · mem 278 MiB of 512 MiB (54%)
- **research** running · up 3d 15h · restarts 2 · CPU 0.0% · mem 982 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 3d 15h · restarts 0 · CPU 2.2% · mem 210 MiB of 512 MiB (41%)

## Disk
- data/: 6.74 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.3 of 95.8 GB used

## Checkout
- main @ 1c21cea (code 5dc714a) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 11-05 07:50 UTC (0m ago) · HEAD last moved 11-05 07:40 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 07:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 07:50 UTC (0m ago), exit 0, 2.3 s
- trader_autodeploy: last 11-05 07:07 UTC (43m ago), exit 0, 3.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 07:50 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 8ad527f0e591 · Lab 8ad527f0e591 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 07:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T07:51:03+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"5dc714a","commit":"1c21cea","head_moved":"2026-11-05T07:40:56+00:00","last_fetch":"2026-11-05T07:50:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":253.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":313796},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":0.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1524340},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":14.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":313815},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":27.0,"restarts":0,"service":"db","state":"running","uptime_s":1524340},{"commit":null,"cpu_pct":4.19,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":462.0,"restarts":24,"service":"harvester","state":"running","uptime_s":43667},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":12.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":313849},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":278.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":313813},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":981.5,"restarts":2,"service":"research","state":"running","uptime_s":313784},{"commit":"efc9857b8379","cpu_pct":2.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.3,"restarts":0,"service":"trader","state":"running","uptime_s":315005}],"cron":{"lab_ops":{"at":"2026-11-05T07:50:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T07:50:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-11-05T07:07:05+00:00","exit":0,"seconds":3.5}},"disk":{"data_gb":6.74,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T07:50:51+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8ad527f0e591","bundle_pending":null,"lab_bundle":"8ad527f0e591","last_ok":"2026-11-05T07:50:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
