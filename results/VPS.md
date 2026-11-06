# VPS · 2026-11-06 19:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 3h · restarts 2 · CPU 163.4% · mem 296 MiB of 3008 MiB (10%)
- **autoheal** running (healthy) · up 19d 3h · restarts 0 · CPU 12.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5d 3h · restarts 53 · CPU 7.7% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 19d 3h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 1h 19m · restarts 26 · CPU 0.0% · mem 24 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 5d 3h · restarts 2 · CPU 17.1% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 5d 3h · restarts 2 · CPU 0.0% · mem 361 MiB of 512 MiB (71%)
- **research** running · up 5d 3h · restarts 2 · CPU 0.0% · mem 1538 MiB of 4096 MiB (38%)
- **trader** running (healthy) · up 5d 3h · restarts 0 · CPU 96.8% · mem 204 MiB of 512 MiB (40%)

## Disk
- data/: 6.78 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 47.2 of 95.8 GB used

## Checkout
- main @ d2ee482 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-06 19:44 UTC (0m ago) · HEAD last moved 11-06 19:35 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 19:44 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-06 19:45 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-06 19:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 19:44 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e760d1c7b3aa · Lab e760d1c7b3aa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 19:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-06 18:25:29 UTC (1×): `2026-11-06 18:25:29,401 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-06T06:08:36Z and none succeeded (reasons: free_limit 1, provider_error 83, stalled 334, timeout `

```json vps-facts
{"at":"2026-11-06T19:45:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"d2ee482","head_moved":"2026-11-06T19:35:31+00:00","last_fetch":"2026-11-06T19:44:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":163.36,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":296.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":443037},{"commit":null,"cpu_pct":12.03,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1653580},{"commit":null,"cpu_pct":7.72,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":443056},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":1653580},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":24.2,"restarts":26,"service":"harvester","state":"running","uptime_s":4773},{"commit":null,"cpu_pct":17.14,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":443089},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":361.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":443053},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1538.0,"restarts":2,"service":"research","state":"running","uptime_s":443025},{"commit":"efc9857b8379","cpu_pct":96.8,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":203.7,"restarts":0,"service":"trader","state":"running","uptime_s":444246}],"cron":{"lab_ops":{"at":"2026-11-06T19:44:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-06T19:45:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-06T19:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.78,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":47.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-06 18:25:29","line":"2026-11-06 18:25:29,401 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-06T06:08:36Z and none succeeded (reasons: free_limit 1, provider_error 83, stalled 334, timeout "}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T19:45:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e760d1c7b3aa","bundle_pending":null,"lab_bundle":"e760d1c7b3aa","last_ok":"2026-11-06T19:44:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
