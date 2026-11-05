# VPS · 2026-11-04 23:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 7h · restarts 2 · CPU 0.0% · mem 253 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 7h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 7h · restarts 53 · CPU 0.3% · mem 77 MiB of 256 MiB (30%)
- **db** running (healthy) · up 17d 7h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 4h 14m · restarts 24 · CPU 2.0% · mem 533 MiB of 1152 MiB (46%)
- **lab-api** running (healthy) · up 3d 7h · restarts 2 · CPU 0.4% · mem 16 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 7h · restarts 2 · CPU 0.0% · mem 288 MiB of 512 MiB (56%)
- **research** running · up 3d 7h · restarts 2 · CPU 0.0% · mem 1113 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 2.8% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.7 of 95.8 GB used

## Checkout
- main @ 5b3821f (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-04 23:57 UTC (0m ago) · HEAD last moved 11-04 23:50 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 23:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 23:55 UTC (3m ago), exit 0, 3.5 s
- trader_autodeploy: last 11-04 23:07 UTC (50m ago), exit 0, 8.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 23:57 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 23:58 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T23:58:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"5b3821f","head_moved":"2026-11-04T23:50:25+00:00","last_fetch":"2026-11-04T23:57:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":253.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":285417},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1495961},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":285436},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.0,"restarts":0,"service":"db","state":"running","uptime_s":1495961},{"commit":null,"cpu_pct":2.02,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":532.8,"restarts":24,"service":"harvester","state":"running","uptime_s":15288},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":285469},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":287.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":285433},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1113.1,"restarts":2,"service":"research","state":"running","uptime_s":285405},{"commit":"efc9857b8379","cpu_pct":2.76,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.0,"restarts":0,"service":"trader","state":"running","uptime_s":286626}],"cron":{"lab_ops":{"at":"2026-11-04T23:57:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T23:55:04+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-11-04T23:07:11+00:00","exit":0,"seconds":8.9}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.7},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T23:58:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T23:57:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
