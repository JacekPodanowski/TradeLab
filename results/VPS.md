# VPS · 2026-11-05 06:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 13h · restarts 2 · CPU 0.0% · mem 252 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 14h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 13h · restarts 53 · CPU 0.3% · mem 34 MiB of 256 MiB (13%)
- **db** running (healthy) · up 17d 14h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 10h 50m · restarts 24 · CPU 4.7% · mem 538 MiB of 1152 MiB (47%)
- **lab-api** running (healthy) · up 3d 13h · restarts 2 · CPU 1.0% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 3d 13h · restarts 2 · CPU 0.0% · mem 326 MiB of 512 MiB (64%)
- **research** running · up 3d 13h · restarts 2 · CPU 212.2% · mem 2159 MiB of 4096 MiB (53%)
- **trader** running (healthy) · up 3d 14h · restarts 0 · CPU 2.4% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.73 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.2 of 95.8 GB used

## Checkout
- main @ 6874490 (code 5dc714a) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-05 06:33 UTC (0m ago) · HEAD last moved 11-05 06:22 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-05 06:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-05 06:30 UTC (3m ago), exit 0, 2.6 s
- trader_autodeploy: last 11-05 06:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-05 06:33 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 16ceeb3b75a0 · Lab 16ceeb3b75a0 · the same

## Research
- ON (default: default on) · queue 3 task(s), about 0.0 h · status 11-05 06:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-04 19:43:15 UTC (1×): `2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-05T06:34:02+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"5dc714a","commit":"6874490","head_moved":"2026-11-05T06:22:18+00:00","last_fetch":"2026-11-05T06:33:56+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":251.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":309175},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1519719},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":33.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":309194},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.7,"restarts":0,"service":"db","state":"running","uptime_s":1519719},{"commit":null,"cpu_pct":4.65,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":537.9,"restarts":24,"service":"harvester","state":"running","uptime_s":39047},{"commit":null,"cpu_pct":1.02,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":309228},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":325.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":309192},{"commit":null,"cpu_pct":212.2,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2158.6,"restarts":2,"service":"research","state":"running","uptime_s":309164},{"commit":"efc9857b8379","cpu_pct":2.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.2,"restarts":0,"service":"trader","state":"running","uptime_s":310385}],"cron":{"lab_ops":{"at":"2026-11-05T06:33:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-05T06:30:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-11-05T06:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.73,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.2},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-04 19:43:15","line":"2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":3,"next_change":null,"queue_eta_h":0.0,"queue_tasks":3,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-05T06:34:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"16ceeb3b75a0","bundle_pending":null,"lab_bundle":"16ceeb3b75a0","last_ok":"2026-11-05T06:33:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
