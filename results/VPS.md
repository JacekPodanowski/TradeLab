# VPS · 2026-11-06 01:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 9h · restarts 2 · CPU 0.0% · mem 270 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 9h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 9h · restarts 53 · CPU 0.2% · mem 14 MiB of 256 MiB (5%)
- **db** running (healthy) · up 18d 9h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 5h 32m · restarts 25 · CPU 7.2% · mem 453 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 4d 9h · restarts 2 · CPU 0.3% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 4d 9h · restarts 2 · CPU 0.0% · mem 338 MiB of 512 MiB (66%)
- **research** running · up 4d 9h · restarts 2 · CPU 0.0% · mem 1468 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 4d 9h · restarts 0 · CPU 6.1% · mem 216 MiB of 512 MiB (42%)

## Disk
- data/: 6.77 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.8 of 95.8 GB used

## Checkout
- main @ 38c0353 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-06 01:48 UTC (0m ago) · HEAD last moved 11-06 01:33 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 01:48 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 01:45 UTC (4m ago), exit 0, 1.0 s
- trader_autodeploy: last 11-06 01:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 01:48 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 44c24bbf00ac · Lab 44c24bbf00ac · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 01:48 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-06T01:49:03+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"38c0353","head_moved":"2026-11-06T01:33:30+00:00","last_fetch":"2026-11-06T01:48:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":269.7,"restarts":2,"service":"analyzer","state":"running","uptime_s":378476},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1589020},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":13.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":378495},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.3,"restarts":0,"service":"db","state":"running","uptime_s":1589020},{"commit":null,"cpu_pct":7.16,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":452.7,"restarts":25,"service":"harvester","state":"running","uptime_s":19945},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":378528},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":337.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":378492},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1468.4,"restarts":2,"service":"research","state":"running","uptime_s":378464},{"commit":"efc9857b8379","cpu_pct":6.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":215.7,"restarts":0,"service":"trader","state":"running","uptime_s":379685}],"cron":{"lab_ops":{"at":"2026-11-06T01:48:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T01:45:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-11-06T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.77,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.8},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T01:48:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"44c24bbf00ac","bundle_pending":null,"lab_bundle":"44c24bbf00ac","last_ok":"2026-11-06T01:48:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
