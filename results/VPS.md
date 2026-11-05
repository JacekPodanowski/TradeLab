# VPS · 2026-11-05 00:20 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 7h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 7h · restarts 0 · CPU 12.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3d 7h · restarts 53 · CPU 1.3% · mem 61 MiB of 256 MiB (24%)
- **db** running (healthy) · up 17d 7h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 4h 36m · restarts 24 · CPU 145.0% · mem 457 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 3d 7h · restarts 2 · CPU 5.1% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 7h · restarts 2 · CPU 0.0% · mem 278 MiB of 512 MiB (54%)
- **research** running · up 3d 7h · restarts 2 · CPU 1.1% · mem 994 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 7.2% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.0 of 95.8 GB used

## Checkout
- main @ 0378238 (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-05 00:19 UTC (0m ago) · HEAD last moved 11-05 00:06 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 00:19 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 00:20 UTC (0m ago), exit 0, 3.8 s
- trader_autodeploy: last 11-05 00:07 UTC (13m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 00:19 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader d14a1748237b · Lab d14a1748237b · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-05 00:20 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T00:20:06+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"0378238","head_moved":"2026-11-05T00:06:11+00:00","last_fetch":"2026-11-05T00:19:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":252.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":286739},{"commit":null,"cpu_pct":12.04,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1497283},{"commit":null,"cpu_pct":1.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":286758},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":1497283},{"commit":null,"cpu_pct":145.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":457.0,"restarts":24,"service":"harvester","state":"running","uptime_s":16611},{"commit":null,"cpu_pct":5.12,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":286792},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":277.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":286756},{"commit":null,"cpu_pct":1.05,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":994.2,"restarts":2,"service":"research","state":"running","uptime_s":286728},{"commit":"efc9857b8379","cpu_pct":7.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.9,"restarts":0,"service":"trader","state":"running","uptime_s":287949}],"cron":{"lab_ops":{"at":"2026-11-05T00:19:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T00:20:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-11-05T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T00:20:08+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d14a1748237b","bundle_pending":null,"lab_bundle":"d14a1748237b","last_ok":"2026-11-05T00:19:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
