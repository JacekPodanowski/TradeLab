# VPS · 2026-11-06 18:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 1h · restarts 2 · CPU 0.0% · mem 272 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 19d 2h · restarts 0 · CPU 20.3% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5d 1h · restarts 53 · CPU 0.5% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 19d 2h · restarts 0 · CPU 14.6% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 13m · restarts 26 · CPU 12.7% · mem 431 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 5d 1h · restarts 2 · CPU 0.2% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 5d 1h · restarts 2 · CPU 0.0% · mem 357 MiB of 512 MiB (70%)
- **research** running · up 5d 1h · restarts 2 · CPU 0.0% · mem 1537 MiB of 4096 MiB (38%)
- **trader** running (healthy) · up 5d 2h · restarts 0 · CPU 9.2% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.78 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 50.2 of 95.8 GB used

## Checkout
- main @ 4bccc08 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-06 18:38 UTC (0m ago) · HEAD last moved 11-06 18:32 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 18:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 18:35 UTC (3m ago), exit 0, 2.1 s
- trader_autodeploy: last 11-06 18:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 18:38 UTC (1m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e760d1c7b3aa · Lab e760d1c7b3aa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 18:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-06 18:25:29 UTC (1×): `2026-11-06 18:25:29,401 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-06T06:08:36Z and none succeeded (reasons: free_limit 1, provider_error 83, stalled 334, timeout `

```json vps-facts
{"at":"2026-11-06T18:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"4bccc08","head_moved":"2026-11-06T18:32:49+00:00","last_fetch":"2026-11-06T18:38:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":272.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":439075},{"commit":null,"cpu_pct":20.28,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1649619},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":439094},{"commit":null,"cpu_pct":14.59,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.0,"restarts":0,"service":"db","state":"running","uptime_s":1649619},{"commit":null,"cpu_pct":12.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":431.0,"restarts":26,"service":"harvester","state":"running","uptime_s":812},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":439128},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":356.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":439092},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1537.0,"restarts":2,"service":"research","state":"running","uptime_s":439064},{"commit":"efc9857b8379","cpu_pct":9.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":440285}],"cron":{"lab_ops":{"at":"2026-11-06T18:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T18:35:04+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-11-06T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.78,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":50.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-06 18:25:29","line":"2026-11-06 18:25:29,401 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-06T06:08:36Z and none succeeded (reasons: free_limit 1, provider_error 83, stalled 334, timeout "}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T18:38:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e760d1c7b3aa","bundle_pending":null,"lab_bundle":"e760d1c7b3aa","last_ok":"2026-11-06T18:38:01+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
