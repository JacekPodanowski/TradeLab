# VPS · 2026-11-05 07:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 14h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 15h · restarts 0 · CPU 6.4% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3d 14h · restarts 53 · CPU 7.0% · mem 32 MiB of 256 MiB (13%)
- **db** running (healthy) · up 17d 15h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 11h 56m · restarts 24 · CPU 14.5% · mem 597 MiB of 1152 MiB (52%)
- **lab-api** running (healthy) · up 3d 14h · restarts 2 · CPU 0.2% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 14h · restarts 2 · CPU 0.0% · mem 327 MiB of 512 MiB (64%)
- **research** running · up 3d 14h · restarts 2 · CPU 210.4% · mem 2105 MiB of 4096 MiB (51%)
- **trader** running (healthy) · up 3d 15h · restarts 0 · CPU 148.9% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.74 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.3 of 95.8 GB used

## Checkout
- main @ 60aaac3 (code 5dc714a) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-05 07:39 UTC (0m ago) · HEAD last moved 11-05 07:24 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 07:39 UTC (1m ago), exit 0, 0.7 s
- lab_watchdog: last 11-05 07:40 UTC (0m ago), exit 0, 1.0 s
- trader_autodeploy: last 11-05 07:07 UTC (32m ago), exit 0, 3.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 07:39 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 4b464d3c8316 · Lab 4b464d3c8316 · the same

## Research
- ON (default: default on) · queue 34 task(s), about 0.0 h · status 11-05 07:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T07:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"5dc714a","commit":"60aaac3","head_moved":"2026-11-05T07:24:57+00:00","last_fetch":"2026-11-05T07:39:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":313136},{"commit":null,"cpu_pct":6.36,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1523680},{"commit":null,"cpu_pct":7.03,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":32.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":313155},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.6,"restarts":0,"service":"db","state":"running","uptime_s":1523680},{"commit":null,"cpu_pct":14.5,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":597.2,"restarts":24,"service":"harvester","state":"running","uptime_s":43008},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":313189},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":326.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":313153},{"commit":null,"cpu_pct":210.44,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2105.3,"restarts":2,"service":"research","state":"running","uptime_s":313124},{"commit":"efc9857b8379","cpu_pct":148.93,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.2,"restarts":0,"service":"trader","state":"running","uptime_s":314346}],"cron":{"lab_ops":{"at":"2026-11-05T07:39:02+00:00","exit":0,"seconds":0.7},"lab_watchdog":{"at":"2026-11-05T07:40:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-11-05T07:07:05+00:00","exit":0,"seconds":3.5}},"disk":{"data_gb":6.74,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":34,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T07:40:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4b464d3c8316","bundle_pending":null,"lab_bundle":"4b464d3c8316","last_ok":"2026-11-05T07:39:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
