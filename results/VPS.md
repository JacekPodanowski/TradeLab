# VPS · 2026-11-06 02:44 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 10h · restarts 2 · CPU 0.0% · mem 270 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 10h · restarts 53 · CPU 0.2% · mem 19 MiB of 256 MiB (7%)
- **db** running (healthy) · up 18d 10h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 6h 27m · restarts 25 · CPU 11.9% · mem 518 MiB of 1152 MiB (45%)
- **lab-api** running (healthy) · up 4d 10h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 4d 10h · restarts 2 · CPU 0.0% · mem 336 MiB of 512 MiB (66%)
- **research** running · up 4d 10h · restarts 2 · CPU 0.0% · mem 1497 MiB of 4096 MiB (37%)
- **trader** running (healthy) · up 4d 10h · restarts 0 · CPU 5.7% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.77 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.8 of 95.8 GB used

## Checkout
- main @ 4050fd5 (code 5dc714a) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-06 02:43 UTC (0m ago) · HEAD last moved 11-06 02:36 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 02:43 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 02:40 UTC (4m ago), exit 0, 2.8 s
- trader_autodeploy: last 11-06 02:07 UTC (37m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 02:43 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 7f163ce64e53 · Lab 7f163ce64e53 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 02:43 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-06T02:44:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"5dc714a","commit":"4050fd5","head_moved":"2026-11-06T02:36:23+00:00","last_fetch":"2026-11-06T02:43:50+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":269.7,"restarts":2,"service":"analyzer","state":"running","uptime_s":381778},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1592321},{"commit":null,"cpu_pct":0.18,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":381797},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":1592321},{"commit":null,"cpu_pct":11.94,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":517.7,"restarts":25,"service":"harvester","state":"running","uptime_s":23247},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":381830},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":335.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":381794},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1497.1,"restarts":2,"service":"research","state":"running","uptime_s":381766},{"commit":"efc9857b8379","cpu_pct":5.68,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.9,"restarts":0,"service":"trader","state":"running","uptime_s":382987}],"cron":{"lab_ops":{"at":"2026-11-06T02:43:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T02:40:04+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-11-06T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.77,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.8},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T02:43:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"7f163ce64e53","bundle_pending":null,"lab_bundle":"7f163ce64e53","last_ok":"2026-11-06T02:43:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
