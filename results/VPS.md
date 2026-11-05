# VPS · 2026-11-05 00:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 8h · restarts 2 · CPU 0.0% · mem 251 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 8h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3d 8h · restarts 53 · CPU 10.4% · mem 61 MiB of 256 MiB (24%)
- **db** running (healthy) · up 17d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 5h 9m · restarts 24 · CPU 168.9% · mem 551 MiB of 1152 MiB (48%)
- **lab-api** running (healthy) · up 3d 8h · restarts 2 · CPU 1.1% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 8h · restarts 2 · CPU 0.0% · mem 286 MiB of 512 MiB (56%)
- **research** running · up 3d 8h · restarts 2 · CPU 122.9% · mem 2887 MiB of 4096 MiB (70%)
- **trader** running (healthy) · up 3d 8h · restarts 0 · CPU 20.4% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.0 of 95.8 GB used

## Checkout
- main @ 9e986e8 (code 5dc714a) · behind main 0 (as of the last fetch) · 13 changed tracked file(s)
- last fetch 11-05 00:52 UTC (0m ago) · HEAD last moved 11-05 00:37 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 00:52 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 11-05 00:50 UTC (3m ago), exit 0, 0.9 s
- trader_autodeploy: last 11-05 00:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 00:52 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader e4fa30ff30fa · Lab e4fa30ff30fa · the same

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 11-05 00:53 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T00:53:03+00:00","checkout":{"behind":0,"branch":"main","changed":13,"code_commit":"5dc714a","commit":"9e986e8","head_moved":"2026-11-05T00:37:53+00:00","last_fetch":"2026-11-05T00:52:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":288717},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1499260},{"commit":null,"cpu_pct":10.39,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":288735},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":1499260},{"commit":null,"cpu_pct":168.95,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":551.1,"restarts":24,"service":"harvester","state":"running","uptime_s":18588},{"commit":null,"cpu_pct":1.15,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":288769},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":285.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":288733},{"commit":null,"cpu_pct":122.89,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2886.7,"restarts":2,"service":"research","state":"running","uptime_s":288705},{"commit":"efc9857b8379","cpu_pct":20.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.9,"restarts":0,"service":"trader","state":"running","uptime_s":289926}],"cron":{"lab_ops":{"at":"2026-11-05T00:52:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-11-05T00:50:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-11-05T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T00:53:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e4fa30ff30fa","bundle_pending":null,"lab_bundle":"e4fa30ff30fa","last_ok":"2026-11-05T00:52:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
