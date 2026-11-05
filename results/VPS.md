# VPS · 2026-11-05 01:37 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 8h · restarts 2 · CPU 0.0% · mem 251 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 8h · restarts 53 · CPU 35.1% · mem 57 MiB of 256 MiB (22%)
- **db** running (healthy) · up 17d 9h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 5h 53m · restarts 24 · CPU 3.1% · mem 631 MiB of 1152 MiB (55%)
- **lab-api** running (healthy) · up 3d 8h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 8h · restarts 2 · CPU 0.0% · mem 288 MiB of 512 MiB (56%)
- **research** running · up 3d 8h · restarts 2 · CPU 0.0% · mem 1174 MiB of 4096 MiB (29%)
- **trader** running (healthy) · up 3d 9h · restarts 0 · CPU 4.9% · mem 187 MiB of 512 MiB (37%)

## Disk
- data/: 6.7 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.0 of 95.8 GB used

## Checkout
- main @ aae7cd9 (code 5dc714a) · behind main 0 (as of the last fetch) · 17 changed tracked file(s)
- last fetch 11-05 01:36 UTC (0m ago) · HEAD last moved 11-05 01:25 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 01:36 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 01:35 UTC (1m ago), exit 0, 4.6 s
- trader_autodeploy: last 11-05 01:07 UTC (30m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 01:36 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 6cf60c2dcdb2 · Lab 6cf60c2dcdb2 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 01:36 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T01:37:03+00:00","checkout":{"behind":0,"branch":"main","changed":17,"code_commit":"5dc714a","commit":"aae7cd9","head_moved":"2026-11-05T01:25:29+00:00","last_fetch":"2026-11-05T01:36:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":291356},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1501899},{"commit":null,"cpu_pct":35.12,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":56.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":291375},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.3,"restarts":0,"service":"db","state":"running","uptime_s":1501899},{"commit":null,"cpu_pct":3.06,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":631.4,"restarts":24,"service":"harvester","state":"running","uptime_s":21227},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":291408},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":288.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":291372},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1173.5,"restarts":2,"service":"research","state":"running","uptime_s":291344},{"commit":"efc9857b8379","cpu_pct":4.94,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":186.9,"restarts":0,"service":"trader","state":"running","uptime_s":292565}],"cron":{"lab_ops":{"at":"2026-11-05T01:36:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T01:35:06+00:00","exit":0,"seconds":4.6},"trader_autodeploy":{"at":"2026-11-05T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.7,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T01:36:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"6cf60c2dcdb2","bundle_pending":null,"lab_bundle":"6cf60c2dcdb2","last_ok":"2026-11-05T01:36:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
